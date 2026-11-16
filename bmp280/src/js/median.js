// Median Bacaan — implementasi JavaScript

export function median(...args) {
  const v=[...args[0]].sort((a,b)=>a-b), n=v.length;
  return n%2 ? v[n>>1] : (v[(n>>1)-1]+v[n>>1])/2;
}
