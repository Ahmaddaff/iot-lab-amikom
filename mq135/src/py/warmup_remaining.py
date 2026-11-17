"""Sisa Waktu Pemanasan — implementasi Python."""


def warmup_remaining(*args, **kwargs):
    elapsed = args[0]
    return max(0, 300 - elapsed)
