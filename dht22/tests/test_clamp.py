"""Tes clamp (Batasi Nilai Sensor)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from clamp import clamp


def test_clamp():
    assert clamp(105, 0, 100) == 100
