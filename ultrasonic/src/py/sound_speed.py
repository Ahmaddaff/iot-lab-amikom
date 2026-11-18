"""Kecepatan Suara vs Suhu — implementasi Python."""


def sound_speed(*args, **kwargs):
    t = args[0]
    return 331.3 + 0.606 * t
