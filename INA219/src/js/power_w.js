// Daya dari V & I — implementasi JavaScript

export function power_w(...args) {
  const [v,i]=args; return Math.round(v*i*1000)/1000;
}
