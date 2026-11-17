"""Tes rs_from_volt (Hitung Rs dari Tegangan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from rs_from_volt import rs_from_volt


def test_rs_from_volt():
    assert rs_from_volt(1.65, 10) == 10.0
