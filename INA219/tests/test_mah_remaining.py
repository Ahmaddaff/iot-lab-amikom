"""Tes mah_remaining (Kapasitas mAh Tersisa)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from mah_remaining import mah_remaining


def test_mah_remaining():
    assert mah_remaining(2000, 100, 5) == 1500
