// Hitung Rs dari Tegangan — implementasi JavaScript

export function rs_from_volt(...args) {
  const [v, rl] = args; return v>0 ? rl*(3.3-v)/v : Infinity;
}
