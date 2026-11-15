// Rata-rata Pergerak — implementasi JavaScript

export function moving_avg(...args) {
  const [vals,w] = args; const out=[];
  for (let i=0;i<vals.length;i++){let s=0,n=0;for(let j=Math.max(0,i-w+1);j<=i;j++){s+=vals[j];n++;}out.push(s/n);} return out;
}
