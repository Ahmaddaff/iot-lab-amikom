"""Tes hpa_to_pa (Hectopascal ke Pascal)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from hpa_to_pa import hpa_to_pa


def test_hpa_to_pa():
    assert hpa_to_pa(1013.25) == 101325.0
