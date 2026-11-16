// Tolak Outlier (IQR) — implementasi JavaScript

export function outlier_reject(...args) {
  const [v] = args; if (v.length<4) return v;
  const s=[...v].sort((a,b)=>a-b), q1=s[s.length>>2], q3=s[3*(s.length>>2)], iqr=q3-q1;
  return v.filter(x => x>=q1-1.5*iqr && x<=q3+1.5*iqr);
}
