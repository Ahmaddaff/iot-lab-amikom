// Heat Index (Rothfusz) — implementasi JavaScript

export function heat_index(...args) {
  const [t,rh] = args;
  return -8.784 + 1.611*t + 2.338*rh - 0.146*t*rh - 0.0161*t*t - 0.0134*rh*rh + 0.0210*t*t*rh + 0.0053*t*rh*rh - 0.000021*t*t*rh*rh;
}
