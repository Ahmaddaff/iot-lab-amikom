"""Tes pressure_trend (Tren Tekanan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from pressure_trend import pressure_trend


def test_pressure_trend():
    assert pressure_trend([1010,1011,1013]) == 'naik'
