"""Tes pressure_to_alt (Tekanan ke Ketinggian)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from pressure_to_alt import pressure_to_alt


def test_pressure_to_alt():
    assert round(pressure_to_alt(1013.25)) == 0
