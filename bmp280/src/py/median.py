"""Median Bacaan — implementasi Python."""


def median(*args, **kwargs):
    v = sorted(args[0]); n = len(v)
    return v[n//2] if n%2 else (v[n//2-1]+v[n//2])/2
