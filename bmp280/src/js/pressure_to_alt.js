// Tekanan ke Ketinggian — implementasi JavaScript

export function pressure_to_alt(...args) {
  const [p, p0=1013.25] = args; return 44330 * (1 - Math.pow(p/p0, 1/5.255));
}
