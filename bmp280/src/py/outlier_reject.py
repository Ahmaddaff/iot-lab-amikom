"""Tolak Outlier (IQR) — implementasi Python."""


def outlier_reject(*args, **kwargs):
    v = args[0]
    if len(v) < 4: return v
    s = sorted(v); q1, q3 = s[len(s)//4], s[3*len(s)//4]
    iqr = q3 - q1
    return [x for x in v if q1-1.5*iqr <= x <= q3+1.5*iqr]
