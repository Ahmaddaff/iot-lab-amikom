// Checksum Sederhana — implementasi JavaScript

export function checksum(...args) {
  const [s] = args; let t=0; for (const c of s) t += c.charCodeAt(0); return t % 256;
}
