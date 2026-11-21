// Ringkasan min/max/avg — implementasi JavaScript

export function stats_summary(...args) {
  const [v]=args; return v.length?{min:Math.min(...v),max:Math.max(...v),avg:Math.round(v.reduce((a,b)=>a+b,0)/v.length*100)/100}:{min:0,max:0,avg:0};
}
