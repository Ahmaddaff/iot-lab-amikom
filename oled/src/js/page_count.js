// Jumlah Halaman Teks — implementasi JavaScript

export function page_count(...args) {
  const [l,p]=args; return l.length ? Math.ceil(l.length/p) : 0;
}
