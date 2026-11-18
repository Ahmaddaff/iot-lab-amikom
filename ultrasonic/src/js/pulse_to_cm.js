// Durasi Pulse ke cm — implementasi JavaScript

export function pulse_to_cm(...args) {
  const [us, temp=20] = args; const v=331.3+0.606*temp; return (us*1e-6*v)/2*100;
}
