"""Find duplicated rows in a sales table before trusting its total.

Run:  python check_duplicates.py
"""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("sales.csv")


def main() -> None:
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    # An extra copy is a row whose every value already appeared above it.
    keys = [tuple(row.values()) for row in rows]
    seen_once = set()
    duplicates = []
    for row, key in zip(rows, keys):
        if key in seen_once:
            duplicates.append(row)
        seen_once.add(key)

    total_with_duplicates = sum(float(row["amount"]) for row in rows)

    seen = set()
    clean_rows = []
    for row, key in zip(rows, keys):
        if key not in seen:
            seen.add(key)
            clean_rows.append(row)
    clean_total = sum(float(row["amount"]) for row in clean_rows)

    print(f"Rows in file:        {len(rows)}")
    print(f"Duplicated rows:     {len(duplicates)}")
    for row in duplicates:
        print(f"  duplicate -> order {row['order_id']}: "
              f"{row['product']} on {row['date']} = {row['amount']}")
    print(f"Total before clean:  {total_with_duplicates:,.0f}")
    print(f"Total after clean:   {clean_total:,.0f}")
    print(f"Difference:          {total_with_duplicates - clean_total:,.0f}")


if __name__ == "__main__":
    main()
