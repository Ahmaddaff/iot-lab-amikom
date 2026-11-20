"""Posisi X Terpusat — implementasi Python."""


def center_x(*args, **kwargs):
    text, width = args
    return max(0, (width - len(text)*6)//2)
