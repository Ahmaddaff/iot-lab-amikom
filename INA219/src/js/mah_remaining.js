// Kapasitas mAh Tersisa — implementasi JavaScript

export function mah_remaining(...args) {
  const [mah,ma,jam]=args; return Math.max(0, mah-ma*jam);
}
