// Hapus Duplikat Berurutan — implementasi JavaScript

export function dedup(...args) {
  const [v]=args; const out=[]; for(const x of v) if(!out.length||out[out.length-1]!==x) out.push(x); return out;
}
