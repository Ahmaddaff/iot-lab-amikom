// Estimasi Volume Kotak — implementasi JavaScript

export function volume_box(...args) {
  const [p,l,t]=args; return Math.round(p*l*t/1e6*1000)/1000;
}
