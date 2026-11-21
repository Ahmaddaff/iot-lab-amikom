"""JSONL Satu Baris — implementasi Python."""


def to_json_line(*args, **kwargs):
    import json
    return json.dumps(args[0], separators=(',', ':'))
