"""Tes current_ma (Arus ke milliampere)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from current_ma import current_ma


def test_current_ma():
    assert current_ma(0.25) == 250
