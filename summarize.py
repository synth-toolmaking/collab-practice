# Reads every CSV file in the sites/ folder and prints a short summary.
# Each student has one file, named after their GitHub username.
# Each row is one website and how many trackers someone counted on it.
import csv
from pathlib import Path
files = sorted(Path("sites").glob("*.csv"))
rows = []
for path in files:
    with open(path, newline="", encoding="utf-8") as f:
        rows.extend(csv.DictReader(f))

# Count the sites and add up all trackers.
total = sum(int(row["trackers"]) for row in rows)
print(f"{len(rows)} sites checked, {total} trackers in total.")
print(f"{len(files)} students added their sites.")