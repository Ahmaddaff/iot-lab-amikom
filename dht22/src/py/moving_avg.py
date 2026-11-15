"""Rata-rata Pergerak — implementasi Python."""


def moving_avg(*args, **kwargs):
    vals, w = args
    return [sum(vals[max(0,i-w+1):i+1])/ (i - max(0,i-w+1) + 1) for i in range(len(vals))]
