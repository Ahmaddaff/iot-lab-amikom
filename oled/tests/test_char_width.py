"""Tes char_width (Lebar Teks Monospace)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from char_width import char_width


def test_char_width():
    assert char_width('ABCD') == 24
