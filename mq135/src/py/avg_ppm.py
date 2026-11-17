"""Rata-rata ppm — implementasi Python."""


def avg_ppm(*args, **kwargs):
    v = args[0]
    return sum(v)/len(v) if v else 0
