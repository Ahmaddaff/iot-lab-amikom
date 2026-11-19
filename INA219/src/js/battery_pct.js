// Persentase Baterai — implementasi JavaScript

export function battery_pct(...args) {
  const [v,vmin,vmax]=args; return Math.round(Math.max(0,Math.min(100,(v-vmin)/(vmax-vmin)*100))*10)/10;
}
