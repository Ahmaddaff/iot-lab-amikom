"""Tes fits_line (Muat dalam Satu Baris)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from fits_line import fits_line


def test_fits_line():
    assert fits_line('Hello', 128) == True
