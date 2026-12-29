# Duplicate Row Checker

One duplicated row can make a whole report lie. This small project shows
how I check a table for duplicates **before** I trust its total.

## The problem

A sales table had 6 rows. Its total said **12,500** — but one order
(a Monitor, 2,500) was in the table twice. The real total was **10,000**.
A decision made on 12,500 would be made on money that does not exist.

## The data

`sales.csv` is a small sample table I made for this project.
It is not real client or company data.

## How I checked it

- **Python** (`check_duplicates.py`): reads the CSV, finds rows where
  every value repeats, then prints the total before and after cleaning.
- **SQL** (`duplicates.sql`): the same check with
  `GROUP BY ... HAVING COUNT(*) > 1`, plus a clean total using `DISTINCT`.

## The result

```text
Rows in file:        6
Duplicated rows:     1
  duplicate -> order 3: Monitor on 2026-12-03 = 2500
Total before clean:  12,500
Total after clean:   10,000
Difference:          2,500
```

## My rule

**Clean first, analyse second.** Before any report, I check for
duplicates, missing values, and wrong totals — in that order.

## Run it

```bash
python check_duplicates.py
```

No extra libraries needed; it uses only Python's standard library.
