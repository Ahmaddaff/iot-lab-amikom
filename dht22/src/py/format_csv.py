"""Format Baris CSV — implementasi Python."""


def format_csv(*args, **kwargs):
    t, c, rh = args
    return f'{t},{c:.2f},{rh:.2f}'
