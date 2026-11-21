"""Tes rotate_name (Nama File Rotasi)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from rotate_name import rotate_name


def test_rotate_name():
    assert rotate_name('sensor', 2) == 'sensor.002.log'
