// Efisiensi Daya — implementasi JavaScript

export function efficiency(...args) {
  const [po,pi]=args; return pi ? Math.round(po/pi*1000)/10 : 0;
}
