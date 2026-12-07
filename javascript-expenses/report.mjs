import { readFile } from 'node:fs/promises';
import { pathToFileURL } from 'node:url';

export function summarize(expenses) {
  if (!Array.isArray(expenses)) throw new TypeError('Expected an array of expenses');
  const totals = new Map();
  for (const [index, expense] of expenses.entries()) {
    const category = typeof expense?.category === 'string' ? expense.category.trim() : '';
    const amount = expense?.cents;
    if (!category || !Number.isSafeInteger(amount) || amount < 0) {
      throw new TypeError(`Invalid expense at position ${index + 1}`);
    }
    const total = (totals.get(category) ?? 0) + amount;
    if (!Number.isSafeInteger(total)) throw new RangeError(`Total too large for ${category}`);
    totals.set(category, total);
  }
  return [...totals].sort(([a], [b]) => a.localeCompare(b))
    .map(([category, cents]) => ({ category, cents }));
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  try {
    if (process.argv.length !== 3) throw new Error('Usage: node report.mjs <expenses.json>');
    const expenses = JSON.parse(await readFile(process.argv[2], 'utf8'));
    console.log(JSON.stringify(summarize(expenses), null, 2));
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}
