"""Tes in_range (Cek Jarak Aman)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from in_range import in_range


def test_in_range():
    assert in_range(15, 5, 20) == True
