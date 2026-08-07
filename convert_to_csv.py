import gzip
import csv

INPUT_FILE = "datasets/wiki-Vote.txt.gz"
OUTPUT_FILE = "datasets/wiki-Vote.csv"

with gzip.open(INPUT_FILE, "rt") as infile, open(OUTPUT_FILE, "w", newline="") as outfile:
    writer = csv.writer(outfile)

    writer.writerow(["source", "target"])

    for line in infile:
        if line.startswith("#"):
            continue

        parts = line.strip().split()

        if len(parts) != 2:
            continue

        writer.writerow(parts)

print("CSV created successfully!")