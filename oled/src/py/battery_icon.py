"""Ikon Baterai Teks — implementasi Python."""


def battery_icon(*args, **kwargs):
    pct = max(0, min(100, args[0]))
    return '[' + ('█'*round(pct/25)).ljust(4,'░') + ']'
