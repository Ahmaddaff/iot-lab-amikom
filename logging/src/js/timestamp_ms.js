// Format Waktu ms — implementasi JavaScript

export function timestamp_ms(...args) {
  const [t]=args; return `${Math.floor(t/1000)}.${String(Math.floor(t%1000)).padStart(3,'0')}s`;
}
