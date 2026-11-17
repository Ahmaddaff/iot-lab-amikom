// Sisa Waktu Pemanasan — implementasi JavaScript

export function warmup_remaining(...args) {
  const [elapsed] = args; return Math.max(0, 300 - elapsed);
}
