// Batasi Nilai Sensor — implementasi JavaScript

export function clamp(...args) {
  const [v,lo,hi] = args; return Math.max(lo, Math.min(hi, v));
}
