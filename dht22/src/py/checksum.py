"""Checksum Sederhana — implementasi Python."""


def checksum(*args, **kwargs):
    return sum(ord(c) for c in args[0]) % 256
