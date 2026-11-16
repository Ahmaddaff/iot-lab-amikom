// Tren Tekanan — implementasi JavaScript

export function pressure_trend(...args) {
  const [vals] = args; return vals[vals.length-1] > vals[0]+1 ? 'naik' : vals[vals.length-1] < vals[0]-1 ? 'turun' : 'stabil';
}
