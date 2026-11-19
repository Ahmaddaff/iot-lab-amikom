"""Efisiensi Daya — implementasi Python."""


def efficiency(*args, **kwargs):
    pout, pin_ = args
    return round(pout/pin_*100, 1) if pin_ else 0
