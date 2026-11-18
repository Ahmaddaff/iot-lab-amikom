"""Selisih Jarak — implementasi Python."""


def distance_delta(*args, **kwargs):
    a, b = args
    return round(abs(a-b), 2)
