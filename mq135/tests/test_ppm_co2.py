"""Tes ppm_co2 (Estimasi ppm CO2)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from ppm_co2 import ppm_co2


def test_ppm_co2():
    assert ppm_co2(1.0) > 100
