"""Kategori Kualitas Udara — implementasi Python."""


def air_quality(*args, **kwargs):
    ppm = args[0]
    return 'baik' if ppm < 600 else 'sedang' if ppm < 1000 else 'buruk'
