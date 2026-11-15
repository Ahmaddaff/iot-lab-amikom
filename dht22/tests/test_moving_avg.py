"""Tes moving_avg (Rata-rata Pergerak)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from moving_avg import moving_avg


def test_moving_avg():
    assert moving_avg([10,20,30], 2)[-1] == 25
