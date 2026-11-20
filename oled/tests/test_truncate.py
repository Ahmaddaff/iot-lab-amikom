"""Tes truncate (Potong Teks + Elipsis)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from truncate import truncate


def test_truncate():
    assert truncate('Halo Dunia', 6) == 'Halo …'
