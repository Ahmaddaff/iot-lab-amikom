// Koreksi Permukaan Laut — implementasi JavaScript

export function sea_level_correction(...args) {
  const [p,h,t] = args; return p / Math.pow(1 - 0.0065*h/(t+0.0065*h+273.15), 5.257);
}
