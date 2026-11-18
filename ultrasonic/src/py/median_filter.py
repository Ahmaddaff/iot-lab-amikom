"""Median Filter 3 Sampel — implementasi Python."""


def median_filter(*args, **kwargs):
    v = sorted(args[0])[:3]
    return v[1] if len(v) == 3 else (sum(v)/len(v) if v else 0)
