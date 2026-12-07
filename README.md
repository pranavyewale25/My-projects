# Java and JavaScript Portfolio Projects

Two AI-assisted portfolio demos prepared for Pranav Rakesh Yewale.

## Java Inventory Report

Reads tab-separated stock movements (SKU and signed quantity), rejects invalid movements, and prints stock balances sorted by SKU. Run from the repository root with Java 17 or later:

```sh
java java-inventory/InventoryReport.java java-inventory/sample.tsv
```

Expected balances: DRILL 3 and SAW 3.

## JavaScript Expense Report

Reads JSON expenses, validates amounts, and reports totals by category. Amounts use integer cents to avoid decimal rounding errors. Run from the repository root with Node.js 18 or later:

```sh
node javascript-expenses/report.mjs javascript-expenses/sample.json
```

Expected totals: Books 1200 cents and Travel 800 cents.
