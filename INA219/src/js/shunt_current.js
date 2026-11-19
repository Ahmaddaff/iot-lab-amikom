// Arus dari Tegangan Shunt — implementasi JavaScript

export function shunt_current(...args) {
  const [v,r]=args; return v/r;
}
