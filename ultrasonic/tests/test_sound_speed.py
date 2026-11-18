"""Tes sound_speed (Kecepatan Suara vs Suhu)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from sound_speed import sound_speed


def test_sound_speed():
    assert round(sound_speed(20)) == 343
