"""Tes celsius_to_f (Konversi Celsius ke Fahrenheit)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from celsius_to_f import celsius_to_f


def test_celsius_to_f():
    assert round(celsius_to_f(100)) == 212
