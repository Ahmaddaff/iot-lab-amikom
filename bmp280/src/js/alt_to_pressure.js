// Ketinggian ke Tekanan — implementasi JavaScript

export function alt_to_pressure(...args) {
  const [h] = args; return 1013.25 * Math.pow(1 - h/44330, 5.255);
}
