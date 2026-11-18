"""Cek Jarak Aman — implementasi Python."""


def in_range(*args, **kwargs):
    d, mn, mx = args
    return mn <= d <= mx
