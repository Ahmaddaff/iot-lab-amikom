"""cm ke Durasi Pulse — implementasi Python."""


def cm_to_pulse(*args, **kwargs):
    cm, temp = args[0], args[1] if len(args)>1 else 20
    v = 331.3 + 0.606*temp
    return (2*cm/100/v) * 1e6
