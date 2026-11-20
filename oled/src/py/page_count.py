"""Jumlah Halaman Teks — implementasi Python."""


def page_count(*args, **kwargs):
    lines, per_page = args
    return (len(lines) + per_page - 1)//per_page if lines else 0
