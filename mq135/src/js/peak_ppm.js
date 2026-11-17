// ppm Puncak — implementasi JavaScript

export function peak_ppm(...args) {
  const [v] = args; return v.length ? Math.max(...v) : 0;
}
