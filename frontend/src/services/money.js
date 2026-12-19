// Pesos colombianos enteros, con separador de miles incluso para cuatro cifras.
export const cop = n => '$ ' + Math.trunc(Number(n) || 0).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');

export const wholeMoneyPattern = '[0-9]+|[0-9]{1,3}(?:\\.[0-9]{3})+';
export function normalizeMoneyInput(value) {
  const text = String(value ?? '');
  return /^(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)$/.test(text)
    ? text.replace(/\./g, '') : text;
}
export function groupMoneyInput(value) {
  const text = String(value ?? '');
  return /^[0-9]+$/.test(text) ? text.replace(/\B(?=(\d{3})+(?!\d))/g, '.') : text;
}
