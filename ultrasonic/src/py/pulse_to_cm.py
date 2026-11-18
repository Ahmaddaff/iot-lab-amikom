"""Durasi Pulse ke cm — implementasi Python."""


def pulse_to_cm(*args, **kwargs):
    us, temp = args[0], args[1] if len(args)>1 else 20
    v = 331.3 + 0.606*temp
    return (us * 1e-6 * v) / 2 * 100
