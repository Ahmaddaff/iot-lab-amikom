"""Tes pulse_to_cm (Durasi Pulse ke cm)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from pulse_to_cm import pulse_to_cm


def test_pulse_to_cm():
    assert round(pulse_to_cm(588)) == 10
