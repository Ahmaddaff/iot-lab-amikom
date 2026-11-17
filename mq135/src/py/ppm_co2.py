"""Estimasi ppm CO2 — implementasi Python."""


def ppm_co2(*args, **kwargs):
    ratio = args[0]
    return 116.6020682 * (ratio ** -2.769034857)
