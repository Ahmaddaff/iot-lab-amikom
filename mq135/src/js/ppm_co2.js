// Estimasi ppm CO2 — implementasi JavaScript

export function ppm_co2(...args) {
  const [ratio] = args; return 116.6020682 * Math.pow(ratio, -2.769034857);
}
