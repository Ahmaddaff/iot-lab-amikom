// Kategori Kualitas Udara — implementasi JavaScript

export function air_quality(...args) {
  const [ppm] = args; return ppm<600?'baik':ppm<1000?'sedang':'buruk';
}
