"""Energi Wh — implementasi Python."""


def energy_wh(*args, **kwargs):
    v, ah = args
    return round(v*ah, 3)
