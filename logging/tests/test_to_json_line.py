"""Tes to_json_line (JSONL Satu Baris)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from to_json_line import to_json_line


def test_to_json_line():
    assert '"a":1' in to_json_line({'a':1})
