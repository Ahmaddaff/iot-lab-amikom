// Energi Wh — implementasi JavaScript

export function energy_wh(...args) {
  const [v,ah]=args; return Math.round(v*ah*1000)/1000;
}
