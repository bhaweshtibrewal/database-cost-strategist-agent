#!/usr/bin/env python3
"""Free-tier database headroom: estimate awake hours and check every data limit against your own numbers.

  python3 db_headroom.py awake --timer-minutes 15 --idle-suspend 5 --busy-minutes 1 --allowance 150
  python3 db_headroom.py awake --wakes-per-day 40 --idle-suspend 5 --busy-minutes 2 --compute-units 0.5 --allowance 150
  python3 db_headroom.py awake --held-connections --idle-suspend 5 --allowance 150
  python3 db_headroom.py headroom limits.json          share used per limit, ok / WARN / ALERT
  python3 db_headroom.py template > limits.json        an empty limits file to fill

No provider numbers are built in. Take every allowance from the pricing page the provider publishes, on the day you fill it.
Standard library only. Read only.
"""
from __future__ import annotations

import argparse
import json
import sys

DAYS = 30.44  # average days in a month
BILLING = ("awake-hours", "storage", "operations", "transfer", "users", "projects")
TEMPLATE = {"warn": 0.7, "alert": 0.9, "limits": [
    {"product": "app-one", "provider": "PROVIDER", "billing": "awake-hours", "scope": "per project",
     "used": 0, "limit": None, "unit": "hours/month", "read_on": "YYYY-MM-DD"},
    {"product": "app-one", "provider": "PROVIDER", "billing": "storage", "scope": "per project",
     "used": 0, "limit": None, "unit": "GB", "read_on": "YYYY-MM-DD"}]}


def awake_hours(timer_minutes=None, wakes_per_day=None, idle_suspend=5.0, busy_minutes=1.0,
                held_connections=False, compute_units=1.0) -> dict:
    """Monthly billed awake hours for a database that sleeps after `idle_suspend` idle minutes."""
    full = 24 * DAYS
    if held_connections:
        return {"awake_hours": full * compute_units, "always_on": True,
                "why": "open idle connections keep it awake all month"}
    if timer_minutes:
        if timer_minutes <= busy_minutes + idle_suspend:
            return {"awake_hours": full * compute_units, "always_on": True,
                    "why": f"a wake every {timer_minutes:g} min comes before it can sleep ({busy_minutes + idle_suspend:g} min)"}
        wakes_per_day = 24 * 60 / timer_minutes
    wakes_per_day = wakes_per_day or 0
    per_wake = busy_minutes + idle_suspend
    hours = min(wakes_per_day * per_wake / 60, 24) * DAYS * compute_units
    return {"awake_hours": hours, "always_on": hours >= full * compute_units,
            "why": f"{wakes_per_day:g} wakes a day x {per_wake:g} min awake each"}


def level(share: float, warn: float, alert: float) -> str:
    for name, edge in (("ALERT", alert), ("WARN", warn)):
        if share >= edge:
            return name
    return "ok"


def headroom(cfg: dict) -> list[dict]:
    warn, alert = cfg.get("warn", 0.7), cfg.get("alert", 0.9)
    rows = []
    for item in cfg.get("limits", []):
        row = dict(item)
        if item.get("billing") not in BILLING:
            row.update(state="CHECK", detail=f"billing must be one of {', '.join(BILLING)}")
        elif not item.get("limit"):
            row.update(state="NO LIMIT", detail="read the limit from the provider page and fill it in")
        else:
            share = float(item.get("used", 0)) / float(item["limit"])
            row.update(share=share, state=level(share, warn, alert),
                       detail=f"{item.get('used', 0):g} of {item['limit']:g} {item.get('unit', '')} ({share:.0%})")
        if not item.get("read_on") or "Y" in str(item.get("read_on")):
            row["detail"] += "; limit has no read_on date"
        rows.append(row)
    return rows


# Self-setup: project facts from .crew/ (a flag you type wins, then the saved key, then the built-in default).
CREW_SLUG = "database-cost-strategist-agent"
CREW_KEYS = {'db_idle_suspend_minutes': ('--idle-suspend', 'awake'), 'db_free_awake_hours': ('--allowance', 'awake'), 'db_compute_units': ('--compute-units', 'awake')}


def _read_crew_keys(path):
    """Read `key: value` lines above the first `## ` heading of a .crew/ file. Missing file: no keys."""
    import re as _re
    keys = {}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return keys
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = _re.match(r"^\s*(?:[-*]\s+)?([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m:
            keys[m.group(1).lower()] = m.group(2)
    return keys


def _with_crew_profile(argv):
    """Take out --profile PATH (default .crew/profile.md) and fill flags the user did not type from the saved keys."""
    import os as _os
    path, rest, i = _os.path.join(".crew", "profile.md"), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--profile" and i + 1 < len(argv):
            path, i = argv[i + 1], i + 2
            continue
        if a.startswith("--profile="):
            path, i = a.split("=", 1)[1], i + 1
            continue
        rest.append(a)
        i += 1
    keys = _read_crew_keys(path)
    keys.update(_read_crew_keys(_os.path.join(_os.path.dirname(path) or ".", CREW_SLUG + ".md")))
    for key, (flag, sub) in CREW_KEYS.items():
        if key not in keys or (sub and sub not in rest) or "-h" in rest or "--help" in rest:
            continue
        if any(x == flag or x.startswith(flag + "=") for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv=None, out=sys.stdout) -> int:
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("awake")
    a.add_argument("--timer-minutes", type=float, help="something wakes the database every N minutes")
    a.add_argument("--wakes-per-day", type=float, help="or: separate visits a day that reach the database")
    a.add_argument("--idle-suspend", type=float, default=5.0, help="minutes idle before it sleeps (provider page)")
    a.add_argument("--busy-minutes", type=float, default=1.0, help="minutes of real work per wake")
    a.add_argument("--held-connections", action="store_true", help="the app keeps idle connections open")
    a.add_argument("--compute-units", type=float, default=1.0, help="size multiplier the provider bills by")
    a.add_argument("--allowance", type=float, help="free awake hours a month (provider page)")
    h = sub.add_parser("headroom")
    h.add_argument("config")
    sub.add_parser("template")
    args = p.parse_args(argv)
    if args.cmd == "template":
        print(json.dumps(TEMPLATE, indent=2), file=out)
        return 0
    if args.cmd == "awake":
        r = awake_hours(args.timer_minutes, args.wakes_per_day, args.idle_suspend, args.busy_minutes,
                        args.held_connections, args.compute_units)
        print(f"about {r['awake_hours']:,.0f} billed hours a month ({r['why']})", file=out)
        if args.allowance:
            share = r["awake_hours"] / args.allowance
            print(f"{share:.0%} of the {args.allowance:g}-hour allowance: {level(share, 0.7, 0.9)}", file=out)
            return 1 if share >= 1 else 0
        return 0
    with open(args.config, encoding="utf-8") as fh:
        rows = headroom(json.load(fh))
    for r in rows:
        print(f"[{r['state']:>8}] {r.get('product')} / {r.get('provider')} / {r.get('billing')}: {r['detail']}", file=out)
    return 1 if any(r["state"] == "ALERT" for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
