"""Tes energy_wh (Energi Wh)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from energy_wh import energy_wh


def test_energy_wh():
    assert energy_wh(12, 2) == 24.0
