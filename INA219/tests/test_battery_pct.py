"""Tes battery_pct (Persentase Baterai)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from battery_pct import battery_pct


def test_battery_pct():
    assert battery_pct(3.85, 3.3, 4.2) > 50
