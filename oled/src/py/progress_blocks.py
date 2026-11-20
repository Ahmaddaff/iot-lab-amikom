"""Progress Bar Blok — implementasi Python."""


def progress_blocks(*args, **kwargs):
    pct = max(0, min(100, args[0]))
    n = round(pct/10)
    return '█'*n + '░'*(10-n)
