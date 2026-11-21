"""Hapus Duplikat Berurutan — implementasi Python."""


def dedup(*args, **kwargs):
    v = args[0]
    out = []
    for x in v:
        if not out or out[-1] != x: out.append(x)
    return out
