"""Tes median_filter (Median Filter 3 Sampel)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from median_filter import median_filter


def test_median_filter():
    assert median_filter([10,50,12]) == 12
