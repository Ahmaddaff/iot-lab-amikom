"""Tes progress_blocks (Progress Bar Blok)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from progress_blocks import progress_blocks


def test_progress_blocks():
    assert progress_blocks(50) == '█████░░░░░'
