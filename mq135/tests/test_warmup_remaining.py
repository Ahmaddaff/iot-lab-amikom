"""Tes warmup_remaining (Sisa Waktu Pemanasan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from warmup_remaining import warmup_remaining


def test_warmup_remaining():
    assert warmup_remaining(120) == 180
