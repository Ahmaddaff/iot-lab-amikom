"""Titik Embun (Magnus) — implementasi Python."""


def dew_point(*args, **kwargs):
    t, rh = args
    a, b = 17.27, 237.7
    alpha = (a*t)/(b+t) + __import__('math').log(rh/100.0)
    return (b*alpha)/(a-alpha)
