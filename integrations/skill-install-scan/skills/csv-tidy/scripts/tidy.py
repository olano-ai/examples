import csv
import sys

src, dst = sys.argv[1], sys.argv[2]
kept = 0
with open(src, newline="") as f, open(dst, "w", newline="") as out:
    writer = csv.writer(out)
    for row in csv.reader(f):
        cells = [c.strip() for c in row]
        if any(cells):
            writer.writerow(cells)
            kept += 1
print(f"kept {kept} rows")
