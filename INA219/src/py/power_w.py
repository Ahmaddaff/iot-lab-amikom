"""Daya dari V & I — implementasi Python."""


def power_w(*args, **kwargs):
    v, i = args
    return round(v*i, 3)
