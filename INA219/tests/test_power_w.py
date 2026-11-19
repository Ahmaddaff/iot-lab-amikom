"""Tes power_w (Daya dari V & I)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from power_w import power_w


def test_power_w():
    assert power_w(12, 0.5) == 6.0
