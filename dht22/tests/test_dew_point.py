"""Tes dew_point (Titik Embun (Magnus))."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from dew_point import dew_point


def test_dew_point():
    assert dew_point(20, 50) < 20
