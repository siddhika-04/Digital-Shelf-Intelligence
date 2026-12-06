import gzip
import json
from collections import defaultdict

FILE_PATH = "data/raw/meta_All_Beauty.json.gz"

duplicates = defaultdict(list)

print("Reading full dataset...")

with gzip.open(FILE_PATH, "rt", encoding="utf-8") as file:
    for line in file:
        if not line.strip():
            continue

        product = json.loads(line)
        asin = product.get("asin")

        if asin:
            duplicates[asin].append(product)

duplicate_groups = {
    asin: records
    for asin, records in duplicates.items()
    if len(records) > 1
}

identical_groups = 0
different_groups = 0
different_columns = defaultdict(int)

for asin, records in duplicate_groups.items():

    differences = []

    all_columns = set()
    for record in records:
        all_columns.update(record.keys())

    for column in all_columns:
        values = {
            json.dumps(
                record.get(column),
                sort_keys=True,
                ensure_ascii=False
            )
            for record in records
        }

        if len(values) > 1:
            differences.append(column)
            different_columns[column] += 1

    if differences:
        different_groups += 1
    else:
        identical_groups += 1

print("\n===== COMPLETE DUPLICATE ANALYSIS =====")
print("Duplicate groups:", len(duplicate_groups))
print("Completely identical groups:", identical_groups)
print("Groups with differences:", different_groups)

print("\n===== COLUMN-WISE DIFFERENCES =====")

if different_columns:
    for column, count in sorted(different_columns.items()):
        print(f"{column}: {count} groups")
else:
    print("No column differences found.")

print("\nComplete duplicate verification finished.")