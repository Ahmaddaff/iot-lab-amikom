"""Arus dari Tegangan Shunt — implementasi Python."""


def shunt_current(*args, **kwargs):
    vshunt, rshunt = args
    return vshunt / rshunt
