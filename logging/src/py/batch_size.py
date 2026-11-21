"""Ukuran Batch — implementasi Python."""


def batch_size(*args, **kwargs):
    items, size = args
    return [items[i:i+size] for i in range(0, len(items), size)]
