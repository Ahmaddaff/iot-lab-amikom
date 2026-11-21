"""Format Waktu ms — implementasi Python."""


def timestamp_ms(*args, **kwargs):
    t = args[0]
    return f'{int(t//1000)}.{int(t%1000):03d}s'
