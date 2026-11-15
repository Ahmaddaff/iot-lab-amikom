// Format Baris CSV — implementasi JavaScript

export function format_csv(...args) {
  const [t,c,rh] = args; return `${t},${c.toFixed(2)},${rh.toFixed(2)}`;
}
