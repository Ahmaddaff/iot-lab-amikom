"""Tes adc_to_volt (ADC ke Tegangan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from adc_to_volt import adc_to_volt


def test_adc_to_volt():
    assert round(adc_to_volt(4095), 2) == 3.3
