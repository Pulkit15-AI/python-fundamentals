"""Day 9: CSV examples.

Run from the repo root:
    python Practice/day9_practice.py
"""

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SCORES_FILE = ROOT / "Projects" / "scores.csv"
DEMO_FILE = ROOT / "Practice" / "day9_writer_demo.csv"


# Example 1: csv.reader gives every row as a list of strings.
# newline="" lets the csv module handle line endings itself.
print("Example 1: csv.reader")
with open(SCORES_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    header = next(reader)
    first_row = next(reader)

print("header:", header)
print("first row:", first_row)
print("the score is text:", repr(first_row[2]))
print("as a number:", int(first_row[2]) + 1)


# Example 2: DictReader uses the header as dictionary keys.
print("\nExample 2: csv.DictReader")
with open(SCORES_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    print("column names:", reader.fieldnames)
    for row in reader:
        print(row)
        print(row["student"], "scored", row["score"], "in", row["subject"])
        break


# Example 3: DictWriter turns dictionaries into CSV rows.
print("\nExample 3: csv.DictWriter")
rows_to_write = [
    {"student": "Aarav", "subject": "Maths", "score": 78},
    {"student": "Diya", "subject": "Maths", "score": 92},
]

with open(DEMO_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["student", "subject", "score"])
    writer.writeheader()
    writer.writerows(rows_to_write)

print("wrote:", DEMO_FILE.name)
print(DEMO_FILE.read_text(encoding="utf-8"))
