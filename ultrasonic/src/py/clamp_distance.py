"""Batasi Jarak Valid — implementasi Python."""


def clamp_distance(*args, **kwargs):
    d = args[0]
    return max(2, min(400, d))
