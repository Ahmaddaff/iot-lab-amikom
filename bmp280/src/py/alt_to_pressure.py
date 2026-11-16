"""Ketinggian ke Tekanan — implementasi Python."""


def alt_to_pressure(*args, **kwargs):
    h = args[0]
    return 1013.25 * (1 - h/44330)**5.255
