// Potong Teks + Elipsis — implementasi JavaScript

export function truncate(...args) {
  const [s,m]=args; return s.length<=m?s:s.slice(0,m-1)+'…';
}
