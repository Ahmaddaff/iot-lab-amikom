"""Muat dalam Satu Baris — implementasi Python."""


def fits_line(*args, **kwargs):
    s, width = args
    return len(s)*6 <= width
