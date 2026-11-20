"""Potong Teks + Elipsis — implementasi Python."""


def truncate(*args, **kwargs):
    s, maxc = args
    return s if len(s) <= maxc else s[:maxc-1] + '…'
