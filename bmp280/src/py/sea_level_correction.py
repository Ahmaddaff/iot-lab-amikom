"""Koreksi Permukaan Laut — implementasi Python."""


def sea_level_correction(*args, **kwargs):
    p, h, t = args
    return p / (1 - 0.0065*h/(t + 0.0065*h + 273.15))**5.257
