"""Tes stats_summary (Ringkasan min/max/avg)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from stats_summary import stats_summary


def test_stats_summary():
    assert stats_summary([2,4,6])['avg'] == 4.0
