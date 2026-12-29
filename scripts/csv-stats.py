#!/usr/bin/env python3
"""Print quick numeric statistics for every column of a CSV file.

Usage: ./csv-stats.py data.csv
Non-numeric columns are reported with a count of distinct values.
"""
import csv
import statistics
import sys


def summarize(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        print("No data rows found.")
        return
    print(f"{len(rows)} rows, {len(rows[0])} columns\n")
    for col in rows[0]:
        values = [r[col] for r in rows if r[col] not in (None, "")]
        numbers = []
        for v in values:
            try:
                numbers.append(float(v))
            except ValueError:
                break
        if numbers and len(numbers) == len(values):
            print(
                f"{col}: count={len(numbers)} min={min(numbers):g} "
                f"max={max(numbers):g} mean={statistics.mean(numbers):.4g} "
                f"median={statistics.median(numbers):g} sum={sum(numbers):g}"
            )
        else:
            print(f"{col}: count={len(values)} distinct={len(set(values))}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: csv-stats.py <file.csv>")
    summarize(sys.argv[1])
