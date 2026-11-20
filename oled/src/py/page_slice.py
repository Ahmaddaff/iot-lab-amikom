"""Ambil Isi Halaman — implementasi Python."""


def page_slice(*args, **kwargs):
    lines, per_page, page = args
    return lines[page*per_page:(page+1)*per_page]
