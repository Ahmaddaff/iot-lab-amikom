// cm ke Durasi Pulse — implementasi JavaScript

export function cm_to_pulse(...args) {
  const [cm,temp=20]=args; const v=331.3+0.606*temp; return (2*cm/100/v)*1e6;
}
