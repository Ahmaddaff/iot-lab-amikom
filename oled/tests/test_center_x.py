"""Tes center_x (Posisi X Terpusat)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from center_x import center_x


def test_center_x():
    assert center_x('AB', 128) == 58
