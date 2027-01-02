"""db_headroom.py fit: the sums, the dates and bad input."""
import contextlib
import datetime
import importlib.util
import io
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent / "skills/database-cost-strategist-agent"
spec = importlib.util.spec_from_file_location("db_headroom_fit", ROOT / "scripts/db_headroom.py")
db = importlib.util.module_from_spec(spec)
spec.loader.exec_module(db)


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stderr(err):
        try:
            code = db.main(["fit", *args], out=out)
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue(), err.getvalue()


def block(text, name):
    return next(b for b in text.split("\n\n") if name in b.splitlines()[0])


def test_a_five_minute_timer_keeps_a_sleeping_database_awake():
    _, text, _ = run("--visits-day", "20", "--gb", "0.2", "--timer-minutes", "5")
    # 24 x 30.44 hours x 0.25 = 182.64 compute hours of 100 free, then 182.64 x 0.106 + 0.2 x 0.35 = 19.43
    assert "[TOO SMALL] Neon (postgres): compute hours at 183%" in text and "19.43 USD" in block(text, "Neon")
    _, text, _ = run("--visits-day", "20", "--gb", "0.2")
    assert "[       ok] Neon" in text and "TOO SMALL] Neon" not in text


def test_paid_sum_supabase():
    # 25 + (20 - 8) x 0.125 = 26.50
    _, text, _ = run("--visits-day", "100", "--gb", "20", "--kind", "postgres")
    assert "about 26.50 USD" in block(text, "Supabase") and "TOO SMALL] Supabase" in text
    assert "storage GB at 4,000%" in text or "storage GB at 4000%" in text


def test_daily_limit_and_scanned_rows():
    # 5,000 visits x 2,000 scanned rows = 10 million a day of 5 million free
    _, text, _ = run("--visits-day", "5000", "--gb", "0.1", "--rows-read", "2000", "--kind", "sqlite")
    assert "[TOO SMALL] Cloudflare D1 (sqlite): rows read at 200%" in text


def test_storage_full_in_months_and_flex_cap():
    _, text, _ = run("--visits-day", "10", "--gb", "0.2", "--gb-month", "0.03")
    assert "storage full in 10 months" in block(text, "Supabase")
    _, text, _ = run("--visits-day", "10", "--gb", "7", "--kind", "documents")
    assert "too small as well" in block(text, "MongoDB")


def test_render_is_never_ok_and_nothing_fits_is_exit_1():
    code, text, _ = run("--visits-day", "10", "--gb", "500")
    assert code == 1 and "[     ENDS] Render" in text and "[       ok]" not in text


def test_bad_input():
    assert run("--visits-day", "0", "--gb", "0")[0] == 2
    assert run("--visits-day", "10", "--gb", "0.1", "--timer-minutes", "0")[0] == 2
    assert run("--visits-day", "1,000", "--gb", "0.1")[0] == 2
    assert run("--visits-day", "10")[0] == 2
    assert run("--visits-day", "-5", "--gb", "1")[0] == 2
    assert run("--visits-day", "nan", "--gb", "1")[0] == 2


def test_old_numbers_say_so():
    data = json.loads((ROOT / "references/providers.json").read_text())
    args = type("A", (), dict(visits_day=10, gb=0.1, gb_month=0, timer_minutes=None, held_connections=False, queries=5, rows_read=200,
                              docs_read=20, rows_written=2, out_kb=20, busy_minutes=1, users=0, grow=1, kind=None))
    out = io.StringIO()
    db.print_fit(data, args, out, datetime.date(2027, 6, 1))
    assert "DAYS AGO" in out.getvalue()


def test_every_provider_row_is_complete():
    data = json.loads((ROOT / "references/providers.json").read_text())
    assert re.fullmatch(r"\d{4}-\d\d-\d\d", data["read_on"]) and len(data["providers"]) == 10
    for p in data["providers"]:
        assert p["link"].startswith("https://") and all(p[k] for k in ("quiet", "at_limit", "backups", "scope", "paid")), p["name"]
        assert set(p["free"]) <= set(db.WORDS) and all(per in ("day", "week", "month", "total") for _, per in p["free"].values())


def test_an_added_provider_without_a_storage_limit_is_compared():
    data = json.loads((ROOT / "references/providers.json").read_text())
    row = dict(data["providers"][0], name="Mine", free={"rows_read": [1000000, "month"]}, paid={"name": "Next", "base": 9, "over": {}})
    data["providers"].append(row)
    keep = db.read_text
    db.read_text = lambda path: json.dumps(data) if path == db.PROVIDERS else keep(path)
    try:
        code, text, err = run("--visits-day", "10", "--gb", "0.2", "--gb-month", "0.03")
    finally:
        db.read_text = keep
    assert code == 0 and "11 providers compared" in text and "storage full" not in block(text, "Mine"), err
