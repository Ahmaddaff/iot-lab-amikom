// ADC ke Tegangan — implementasi JavaScript

export function adc_to_volt(...args) {
  const [raw, vref=3.3, bits=12] = args; return raw * vref / (Math.pow(2,bits)-1);
}
