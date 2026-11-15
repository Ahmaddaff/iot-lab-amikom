"""Batasi Nilai Sensor — implementasi Python."""


def clamp(*args, **kwargs):
    v, lo, hi = args
    return max(lo, min(hi, v))
