// Ambil Isi Halaman — implementasi JavaScript

export function page_slice(...args) {
  const [l,p,pg]=args; return l.slice(pg*p,(pg+1)*p);
}
