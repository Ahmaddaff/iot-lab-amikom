// Baris CSV dari Dict — implementasi JavaScript

export function to_csv_row(...args) {
  const [d]=args; return Object.values(d).join(',');
}
