// Titik Embun (Magnus) — implementasi JavaScript

export function dew_point(...args) {
  const [t,rh] = args, a=17.27, b=237.7;
  const alpha = (a*t)/(b+t) + Math.log(rh/100);
  return (b*alpha)/(a-alpha);
}
