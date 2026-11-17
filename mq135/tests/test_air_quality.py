"""Tes air_quality (Kategori Kualitas Udara)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from air_quality import air_quality


def test_air_quality():
    assert air_quality(450) == 'baik'
