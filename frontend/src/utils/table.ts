export function getTableFromQuery(search: string): string {
  const params = new URLSearchParams(search);
  const table = params.get('table');

  if (!table || !/^\d+$/.test(table)) {
    return '—';
  }

  return table;
}
