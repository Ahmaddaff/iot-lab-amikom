"""Bersihkan Kunci — implementasi Python."""


def sanitize_key(*args, **kwargs):
    import re
    return re.sub(r'[^a-z0-9_]', '_', args[0].lower())
