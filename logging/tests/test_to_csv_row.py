"""Tes to_csv_row (Baris CSV dari Dict)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from to_csv_row import to_csv_row


def test_to_csv_row():
    assert to_csv_row({'a':1,'b':2}) == '1,2'
