"""Hitung Rs dari Tegangan — implementasi Python."""


def rs_from_volt(*args, **kwargs):
    v, rl = args
    return rl * (3.3 - v) / v if v > 0 else float('inf')
