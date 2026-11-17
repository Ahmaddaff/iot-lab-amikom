"""Kalibrasi Ro — implementasi Python."""


def calibrate_ro(*args, **kwargs):
    rs_clean, ratio_clean = args
    return rs_clean / ratio_clean
