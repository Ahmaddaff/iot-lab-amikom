"""Parsing Baris Serial — implementasi Python."""


def parse_line(*args, **kwargs):
    line = args[0]
    parts = line.strip().split(',')
    return {'t': float(parts[0]), 'c': float(parts[1]), 'rh': float(parts[2])} if len(parts) >= 3 else {}
