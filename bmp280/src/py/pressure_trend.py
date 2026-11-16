"""Tren Tekanan — implementasi Python."""


def pressure_trend(*args, **kwargs):
    vals = args[0]
    return 'naik' if vals[-1] > vals[0] + 1 else 'turun' if vals[-1] < vals[0] - 1 else 'stabil'
