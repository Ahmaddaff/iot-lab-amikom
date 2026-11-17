"""ADC ke Tegangan — implementasi Python."""


def adc_to_volt(*args, **kwargs):
    raw, vref, bits = args[0], args[1] if len(args)>1 else 3.3, args[2] if len(args)>2 else 12
    return raw * vref / (2**bits - 1)
