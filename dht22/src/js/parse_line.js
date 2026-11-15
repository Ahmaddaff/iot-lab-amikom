// Parsing Baris Serial — implementasi JavaScript

export function parse_line(...args) {
  const [line] = args; const p = line.trim().split(',');
  return p.length>=3 ? {t:+p[0], c:+p[1], rh:+p[2]} : {};
}
