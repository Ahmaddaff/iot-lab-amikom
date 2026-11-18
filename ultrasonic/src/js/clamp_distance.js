// Batasi Jarak Valid — implementasi JavaScript

export function clamp_distance(...args) {
  const [d]=args; return Math.max(2, Math.min(400, d));
}
