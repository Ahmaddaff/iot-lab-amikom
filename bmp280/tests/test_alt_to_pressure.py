"""Tes alt_to_pressure (Ketinggian ke Tekanan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from alt_to_pressure import alt_to_pressure


def test_alt_to_pressure():
    assert round(alt_to_pressure(0)) == 1013
