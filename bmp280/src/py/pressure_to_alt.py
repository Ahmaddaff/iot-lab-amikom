"""Tekanan ke Ketinggian — implementasi Python."""


def pressure_to_alt(*args, **kwargs):
    import math
    p, p0 = args[0], args[1] if len(args)>1 else 1013.25
    return 44330 * (1 - (p/p0)**(1/5.255))
