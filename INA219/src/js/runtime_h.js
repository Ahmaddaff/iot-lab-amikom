// Estimasi Waktu Pakai — implementasi JavaScript

export function runtime_h(...args) {
  const [mah,ma]=args; return ma ? Math.round(mah/ma*100)/100 : 0;
}
