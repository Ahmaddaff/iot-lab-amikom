// Ikon Baterai Teks — implementasi JavaScript

export function battery_icon(...args) {
  const p=Math.max(0,Math.min(100,args[0])); return '['+'█'.repeat(Math.round(p/25)).padEnd(4,'░')+']';
}
