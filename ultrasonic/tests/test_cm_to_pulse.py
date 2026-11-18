"""Tes cm_to_pulse (cm ke Durasi Pulse)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from cm_to_pulse import cm_to_pulse


def test_cm_to_pulse():
    assert round(cm_to_pulse(10)) == 588
