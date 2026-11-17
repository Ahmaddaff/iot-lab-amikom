// Rata-rata ppm — implementasi JavaScript

export function avg_ppm(...args) {
  const [v] = args; return v.length ? v.reduce((a,b)=>a+b,0)/v.length : 0;
}
