// Ukuran Batch — implementasi JavaScript

export function batch_size(...args) {
  const [arr,n]=args; const out=[]; for(let i=0;i<arr.length;i+=n) out.push(arr.slice(i,i+n)); return out;
}
