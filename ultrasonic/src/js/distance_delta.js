// Selisih Jarak — implementasi JavaScript

export function distance_delta(...args) {
  const [a,b]=args; return Math.round(Math.abs(a-b)*100)/100;
}
