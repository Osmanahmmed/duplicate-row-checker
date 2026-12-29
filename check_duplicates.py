"""Check a sales table before trusting its total.

Run:  python check_duplicates.py
"""

import csv
import math
from pathlib import Path

DATA_FILE = Path(__file__).with_name("sales.csv")
COLUMNS = ("order_id", "date", "product", "amount")


def clean_text(value):
    """Ignore extra spaces and letter case: ' monitor ' equals 'Monitor'."""
    return " ".join((value or "").split()).casefold()


def parse_amount(value):
    """Return the amount as a number, or None if it is not a valid number."""
    try:
        amount = float(value)
    except ValueError:
        return None
    return amount if math.isfinite(amount) else None


def check(rows):
    seen = set()
    versions = {}  # order_id -> different rows that use it
    report = {"duplicates": [], "missing": [], "bad_amounts": [],
              "total_before": 0.0, "total_after": 0.0}

    # Line 1 of the file is the header, so data starts at line 2.
    for line, row in enumerate(rows, start=2):
        values = {name: clean_text(row.get(name)) for name in COLUMNS}
        amount = parse_amount(values["amount"])

        empty = [name for name in COLUMNS if not values[name]]
        if empty:
            report["missing"].append((line, empty))
        if values["amount"] and amount is None:
            report["bad_amounts"].append((line, row["amount"]))

        report["total_before"] += amount or 0

        # Compare amounts as numbers, so 2500 equals 2500.00.
        if amount is not None:
            values["amount"] = amount
        key = tuple(values[name] for name in COLUMNS)

        if key in seen:
            report["duplicates"].append(line)
            continue
        seen.add(key)
        report["total_after"] += amount or 0
        if values["order_id"]:
            versions.setdefault(values["order_id"], []).append(line)

    report["conflicts"] = {order: lines for order, lines in versions.items()
                           if len(lines) > 1}
    report["rows"] = len(rows)
    return report


def main():
    # utf-8-sig also reads CSV files saved by Excel.
    with DATA_FILE.open(newline="", encoding="utf-8-sig") as file:
        report = check(list(csv.DictReader(file)))

    print(f"Rows in file:        {report['rows']}")
    print(f"Duplicated rows:     {len(report['duplicates'])}")
    for line in report["duplicates"]:
        print(f"  line {line} repeats an earlier row")
    print(f"Conflicting IDs:     {len(report['conflicts'])}")
    for order, lines in report["conflicts"].items():
        print(f"  order {order} differs between lines {lines}")
    print(f"Missing values:      {len(report['missing'])}")
    for line, names in report["missing"]:
        print(f"  line {line}: {', '.join(names)}")
    print(f"Invalid amounts:     {len(report['bad_amounts'])}")
    for line, value in report["bad_amounts"]:
        print(f"  line {line}: {value!r}")
    print(f"Total before clean:  {report['total_before']:,.0f}")
    print(f"Total after clean:   {report['total_after']:,.0f}")
    print(f"Difference:          {report['total_before'] - report['total_after']:,.0f}")
    if report["conflicts"] or report["missing"] or report["bad_amounts"]:
        print("WARNING: review the rows above before using the total.")


if __name__ == "__main__":
    main()
