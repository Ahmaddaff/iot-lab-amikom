"""Baris CSV dari Dict — implementasi Python."""


def to_csv_row(*args, **kwargs):
    d = args[0]
    vals = [str(d.get(k, '')) for k in d]
    return ','.join(vals)
