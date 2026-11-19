"""Persentase Baterai — implementasi Python."""


def battery_pct(*args, **kwargs):
    v, vmin, vmax = args
    return round(max(0, min(100, (v-vmin)/(vmax-vmin)*100)), 1)
