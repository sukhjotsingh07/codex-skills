import { readFileSync, realpathSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

function integer(value, label) {
  if (!Number.isSafeInteger(value) || value < 0) throw Error('Invalid ' + label);
  return value;
}

function normalize(snapshot) {
  const { currency, lines, discount, total } = snapshot;
  if (!/^[A-Z]{3}$/.test(currency) || typeof currency !== 'string' || !Array.isArray(lines))
    throw Error('Invalid currency or lines');
  const items = new Map();
  const allocations = lines.some(row => row.lineDiscount !== undefined) ? new Map() : null;
  let allocated = 0;
  let gross = 0;
  for (const { id, role, qty, unit, lineDiscount, option = '' } of lines) {
    if (typeof id !== 'string' || !id.trim() || typeof option !== 'string' ||
        !['paid','gift'].includes(role) || !integer(qty, 'qty')) throw Error('Invalid line');
    const key = JSON.stringify([id, role, option, integer(unit, 'unit')]);
    items.set(key, integer((items.get(key) || 0) + qty, 'combined qty'));
    if (allocations) {
      const amount = integer(lineDiscount, 'lineDiscount');
      if (amount > unit * qty) throw Error('Discount exceeds gross line price');
      allocated = integer(allocated + amount, 'allocated discount');
      allocations.set(key, (allocations.get(key) || 0) + amount);
    }
    gross = integer(gross + unit * qty, 'gross');
  }
  if (gross - integer(discount, 'discount') !== integer(total, 'total'))
    throw Error('Gross minus discount must equal merchandise total');
  if (allocations && allocated !== discount) throw Error('Allocations must sum to discount');
  return { currency, items, discount, total, allocations };
}

export function compare(cases) {
  if (!Array.isArray(cases) || !cases.length) throw Error('Supply at least one case');
  const failures = [];
  for (const [i, row] of cases.entries()) {
    let a, b;
    try { a = normalize(row.expected); b = normalize(row.observed); }
    catch (e) { failures.push([i+1, e.message]); continue; }
    if (!!a.allocations !== !!b.allocations) {
      failures.push([i+1, 'Provide lineDiscount on both snapshots']);
    } else if (a.allocations) {
      for (const [key, amount] of a.allocations) {
        if (b.allocations.has(key) && amount !== b.allocations.get(key))
          failures.push([i+1, 'lineDiscount ' + key, amount, b.allocations.get(key)]);
      }
    }
    for (const k of ['currency','discount','total'])
      if (a[k] !== b[k]) failures.push([i+1, k, a[k], b[k]]);
    for (const k of new Set([...a.items.keys(), ...b.items.keys()]))
      if (a.items.get(k) !== b.items.get(k))
        failures.push([i+1, k, a.items.get(k) || 0, b.items.get(k) || 0]);
  }
  return failures;
}

if (process.argv[1] && import.meta.url === pathToFileURL(realpathSync(process.argv[1])).href) {
  try {
    const cases = JSON.parse(readFileSync(process.argv[2], 'utf8').replace(/^\uFEFF/, ''));
    const failures = compare(cases);
    console.log(JSON.stringify({ cases: cases.length, failures }));
    process.exitCode = failures.length ? 1 : 0;
  } catch { console.error('Provide a readable nonempty JSON case array'); process.exitCode = 2; }
}
