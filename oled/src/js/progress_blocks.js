// Progress Bar Blok — implementasi JavaScript

export function progress_blocks(...args) {
  const p=Math.max(0,Math.min(100,args[0])), n=Math.round(p/10); return '█'.repeat(n)+'░'.repeat(10-n);
}
