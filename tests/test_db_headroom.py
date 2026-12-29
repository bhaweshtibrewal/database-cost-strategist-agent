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
