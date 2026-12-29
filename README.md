# Duplicate Row Checker

One duplicated row can make a whole report lie. This small project shows
how I check a table **before** I trust its total.

## The problem

A sales table had 6 rows. Its total said **12,500**, but one order
(a Monitor, 2,500) was in the table twice. The real total was **10,000**.

## What it checks

1. **Duplicated rows**, ignoring extra spaces and letter case.
2. **Conflicting IDs**: the same `order_id` with different data.
3. **Missing values** in any column.
4. **Invalid amounts** in the Python version, such as text instead of a number.

Only duplicates are removed. The other problems are reported for a person
to review, because the script cannot know which value is correct.

## The data

`sales.csv` is a small sample table I made for this project.
It is not real client or company data.

## The result

```text
Rows in file:        6
Duplicated rows:     1
  line 7 repeats an earlier row
Conflicting IDs:     0
Missing values:      0
Invalid amounts:     0
Total before clean:  12,500
Total after clean:   10,000
Difference:          2,500
```

## My rule

**Clean first, analyse second.**

## Run it

```bash
python check_duplicates.py
```

No extra libraries needed; it uses only Python's standard library.
`duplicates.sql` runs the SQL checks on a table named `sales`.
