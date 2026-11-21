// Bersihkan Kunci — implementasi JavaScript

export function sanitize_key(...args) {
  const [s]=args; return s.toLowerCase().replace(/[^a-z0-9_]/g,'_');
}
