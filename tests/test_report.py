import sys; sys.path.insert(0, "src")
from report import morning, evening
def test_gap_not_abnormal():
    out = morning({"date": "x", "sleep": {}})
    assert "gap" in out and "not worn" in out
def test_evening_pct():
    out = evening({"date": "x", "activity": {"steps": 6000, "steps_7day_avg": 5000}})
    assert "+20%" in out
