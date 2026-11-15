"""Tes heat_index (Heat Index (Rothfusz))."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from heat_index import heat_index


def test_heat_index():
    assert heat_index(30, 50) > 30
