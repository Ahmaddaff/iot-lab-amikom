// Posisi X Terpusat — implementasi JavaScript

export function center_x(...args) {
  const [s,w]=args; return Math.max(0, Math.floor((w-s.length*6)/2));
}
