"""Kapasitas mAh Tersisa — implementasi Python."""


def mah_remaining(*args, **kwargs):
    mah, ma, jam = args
    return max(0, mah - ma*jam)
