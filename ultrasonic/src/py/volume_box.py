"""Estimasi Volume Kotak — implementasi Python."""


def volume_box(*args, **kwargs):
    p, l, t = args
    return round(p*l*t/1e6, 3)
