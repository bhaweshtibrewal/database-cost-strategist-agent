import io
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills/database-cost-strategist-agent/scripts"))
import db_headroom as db


def test_held_connections_mean_always_on():
    r = db.awake_hours(held_connections=True)
    assert r["always_on"] and round(r["awake_hours"]) == round(24 * db.DAYS)


def test_timer_faster_than_sleep_is_always_on():
    r = db.awake_hours(timer_minutes=4, idle_suspend=5, busy_minutes=1)
    assert r["always_on"]


def test_slow_timer_sleeps_between_wakes():
    r = db.awake_hours(timer_minutes=60, idle_suspend=5, busy_minutes=1)
    assert not r["always_on"]
    assert abs(r["awake_hours"] - 24 * 6 / 60 * db.DAYS) < 0.01


def test_compute_units_scale_hours():
    small = db.awake_hours(wakes_per_day=30, idle_suspend=5, busy_minutes=1, compute_units=0.5)
    big = db.awake_hours(wakes_per_day=30, idle_suspend=5, busy_minutes=1, compute_units=3)
    assert abs(big["awake_hours"] / small["awake_hours"] - 6) < 1e-9


def test_awake_cli_exit_over_allowance():
    assert db.main(["awake", "--held-connections", "--allowance", "100"], io.StringIO()) == 1
    assert db.main(["awake", "--wakes-per-day", "10", "--allowance", "100"], io.StringIO()) == 0


def test_headroom_states():
    cfg = {"limits": [
        {"product": "a", "provider": "p", "billing": "storage", "used": 0.95, "limit": 1, "unit": "GB", "read_on": "2031-01-02"},
        {"product": "a", "provider": "p", "billing": "users", "used": 10, "limit": None},
        {"product": "b", "provider": "q", "billing": "vibes", "used": 1, "limit": 2, "read_on": "2031-01-02"}]}
    rows = db.headroom(cfg)
    assert [r["state"] for r in rows] == ["ALERT", "NO LIMIT", "CHECK"]
    assert "no read_on date" in rows[1]["detail"]
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "l.json"
        f.write_text(json.dumps(cfg))
        assert db.main(["headroom", str(f)], io.StringIO()) == 1


def test_template_has_no_numbers():
    assert all(x["limit"] is None for x in db.TEMPLATE["limits"])


# --- hard inputs that used to give a false "ok" ------------------------------------------------------------
ROW = {"product": "a", "provider": "p", "billing": "storage", "used": 1, "limit": 100, "unit": "GB", "read_on": "2031-01-02"}


def cli(cfg, name="l.json"):
    import contextlib
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stderr(out):
        f = pathlib.Path(d) / "l.json"
        f.write_bytes(cfg if isinstance(cfg, bytes) else json.dumps(cfg).encode())
        code = db.main(["headroom", str(f.parent / name)], out)
    return code, out.getvalue()


def awake(*args):
    import contextlib
    out = io.StringIO()
    with contextlib.redirect_stderr(out):
        try:
            code = db.main(["awake", *args], out)
        except SystemExit as e:
            code = e.code
    return code, out.getvalue()


def test_warn_and_alert_written_as_percent():
    for warn, alert in ((70, 90), ("70%", "90%"), (0.7, 0.9)):
        code, out = cli({"warn": warn, "alert": alert, "limits": [dict(ROW, used=99)]})
        assert code == 1 and "ALERT" in out, out
    assert cli({"alert": 900, "limits": [ROW]})[0] == 2


def test_awake_needs_to_know_what_wakes_the_database():
    code, out = awake("--allowance", "150")
    assert code == 2 and "say how the database wakes" in out, out
    assert awake("--wakes-per-day", "0", "--allowance", "150")[0] == 0


def test_timer_and_visits_are_added():
    hours = db.awake_hours(timer_minutes=1440, wakes_per_day=40)["awake_hours"]
    assert abs(hours - 41 * 6 / 60 * db.DAYS) < 0.01, hours


def test_awake_at_alert_is_not_exit_0():
    code, out = awake("--wakes-per-day", "46", "--allowance", "150")
    assert "ALERT" in out and code == 1, out
    for bad in (("--timer-minutes", "0"), ("--wakes-per-day", "-5"), ("--held-connections", "--allowance", "0"), ("--wakes-per-day", "nan")):
        assert awake(*bad)[0] == 2, bad


def test_a_value_that_is_not_a_number_is_not_read():
    gone = {k: v for k, v in ROW.items() if k != "used"}
    for row in (dict(ROW, used=None), dict(ROW, used="1,200"), gone, dict(ROW, used=-1), dict(ROW, limit="5 GB"), dict(ROW, limit=-1)):
        code, out = cli({"limits": [ROW, row]})
        assert code == 3 and "NOT READ" in out and "[      ok]" in out, out


def test_missing_limits_and_empty_files_are_not_exit_0():
    assert cli(db.TEMPLATE)[0] == 3
    for cfg in ({"limits": []}, {}, [], b"nope"):
        code, out = cli(cfg)
        assert code == 2 and "error" in out, out
    assert cli({"limits": [ROW]}, "missing.json")[0] == 2


def test_limits_file_with_a_byte_order_mark_is_read():
    assert cli(json.dumps({"limits": [ROW]}).encode("utf-8-sig"))[0] == 0


# --- found on 2 Jan 2027 ------------------------------------------------------------------------------------
def test_an_unfilled_template_row_is_not_zero_use():
    cfg = json.loads(json.dumps(db.TEMPLATE))
    cfg["limits"][0]["limit"] = 150  # the limit is filled in, the use is not
    code, out = cli(cfg)
    assert code == 3 and "0 of 150" not in out and "used is None" in out, out


def test_a_shortened_flag_still_wins_over_the_profile():
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "profile.md"
        f.write_text("db_free_awake_hours: 100\n")
        code, out = awake("--held", "--allow", "1000", "--profile", str(f))
        assert code == 0 and "of the 1000-hour allowance" in out, out
        assert "of the 100-hour allowance" in awake("--held", "--profile", str(f))[1]
