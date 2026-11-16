"""Tes pa_to_hpa (Pascal ke Hectopascal)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from pa_to_hpa import pa_to_hpa


def test_pa_to_hpa():
    assert pa_to_hpa(101325) == 1013.25
