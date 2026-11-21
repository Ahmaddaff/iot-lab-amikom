"""Tes batch_size (Ukuran Batch)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from batch_size import batch_size


def test_batch_size():
    assert batch_size([1,2,3,4,5], 2) == [[1,2],[3,4],[5]]
