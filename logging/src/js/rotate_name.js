// Nama File Rotasi — implementasi JavaScript

export function rotate_name(...args) {
  const [b,i]=args; return `${b}.${String(i).padStart(3,'0')}.log`;
}
