"""Nama File Rotasi — implementasi Python."""


def rotate_name(*args, **kwargs):
    base, idx = args
    return f'{base}.{idx:03d}.log'
