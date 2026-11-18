// Median Filter 3 Sampel — implementasi JavaScript

export function median_filter(...args) {
  const v=[...args[0]].sort((a,b)=>a-b).slice(0,3); return v.length===3?v[1]:(v.reduce((a,b)=>a+b,0)/(v.length||1));
}
