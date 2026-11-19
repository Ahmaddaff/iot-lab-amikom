"""Estimasi Waktu Pakai — implementasi Python."""


def runtime_h(*args, **kwargs):
    mah, ma = args
    return round(mah/ma, 2) if ma else 0
