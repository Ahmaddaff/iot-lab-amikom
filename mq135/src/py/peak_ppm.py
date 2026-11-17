"""ppm Puncak — implementasi Python."""


def peak_ppm(*args, **kwargs):
    v = args[0]
    return max(v) if v else 0
