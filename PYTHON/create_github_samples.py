import csv
import gzip
import json
from pathlib import Path

# ==================================================
# DIGITAL SHELF INTELLIGENCE
# GITHUB SAMPLE DATA GENERATION
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_FILE = PROJECT_ROOT / "DATA" / "RAW" / "meta_All_Beauty.json.gz"

CLEANED_FILE = (
    PROJECT_ROOT
    / "DATA"
    / "CLEANED"
    / "full_dataset"
    / "cleaned_products_full.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "DATA" / "SAMPLES"

RAW_OUTPUT = OUTPUT_DIR / "raw_sample.jsonl"
CLEANED_OUTPUT = OUTPUT_DIR / "cleaned_sample.csv"

SAMPLE_SIZE = 15

QUALITY_CATEGORIES = [
    "Complete",
    "Needs Review",
    "High Data Gaps"
]


# ==================================================
# 1. VALIDATE INPUT FILES
# ==================================================

print("=" * 60)
print("DIGITAL SHELF INTELLIGENCE")
print("GITHUB SAMPLE GENERATION")
print("=" * 60)

if not RAW_FILE.exists():
    raise FileNotFoundError(f"Raw dataset not found: {RAW_FILE}")

if not CLEANED_FILE.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found: {CLEANED_FILE}"
    )


# ==================================================
# 2. SELECT CLEANED SAMPLE RECORDS
# ==================================================

print("\nSelecting cleaned sample records...")

selected_records = []
selected_asins = set()
cleaned_columns = None

category_counts = {
    category: 0
    for category in QUALITY_CATEGORIES
}

with open(
    CLEANED_FILE,
    "r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)
    cleaned_columns = reader.fieldnames

    for row in reader:

        category = row["listing_quality"]
        asin = row["asin"]

        if category not in QUALITY_CATEGORIES:
            continue

        if not asin or asin in selected_asins:
            continue

        if category_counts[category] >= SAMPLE_SIZE:
            continue

        selected_records.append(row)
        selected_asins.add(asin)

        category_counts[category] += 1

        if all(
            category_counts[c] == SAMPLE_SIZE
            for c in QUALITY_CATEGORIES
        ):
            break


# ==================================================
# 3. VALIDATE SAMPLE DISTRIBUTION
# ==================================================

print("\nSelected category distribution:")

for category, count in category_counts.items():

    print(f"{category}: {count}")

if any(
    count != SAMPLE_SIZE
    for count in category_counts.values()
):
    raise ValueError(
        "Could not collect the required number of records."
    )

print("\nTotal selected records:", len(selected_records))


# ==================================================
# 4. MATCH ORIGINAL RAW RECORDS BY ASIN
# ==================================================

print("\nMatching original raw records...")

raw_records = {}
remaining_asins = set(selected_asins)

with gzip.open(
    RAW_FILE,
    "rt",
    encoding="utf-8"
) as file:

    for line in file:

        line = line.strip()

        if not line:
            continue

        try:
            record = json.loads(line)

        except json.JSONDecodeError:
            continue

        asin = record.get("asin")

        if asin in remaining_asins:

            raw_records[asin] = record
            remaining_asins.remove(asin)

        if not remaining_asins:
            break


# ==================================================
# 5. VALIDATE MATCHED RECORDS
# ==================================================

if remaining_asins:

    raise ValueError(
        f"Could not match {len(remaining_asins)} ASIN records."
    )

print("Matched raw records:", len(raw_records))


# ==================================================
# 6. CREATE SAMPLE OUTPUT FILES
# ==================================================

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

# Save original raw records in JSON Lines format

with open(
    RAW_OUTPUT,
    "w",
    encoding="utf-8"
) as file:

    for cleaned_record in selected_records:

        asin = cleaned_record["asin"]

        json.dump(
            raw_records[asin],
            file,
            ensure_ascii=False
        )

        file.write("\n")


# Save corresponding cleaned records

with open(
    CLEANED_OUTPUT,
    "w",
    encoding="utf-8-sig",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=cleaned_columns
    )

    writer.writeheader()
    writer.writerows(selected_records)


# ==================================================
# 7. FINAL VALIDATION
# ==================================================

print("\n" + "=" * 60)
print("GITHUB SAMPLE GENERATION COMPLETED")
print("=" * 60)

print("Raw sample records:", len(raw_records))
print("Cleaned sample records:", len(selected_records))

print("\nCategory distribution:")

for category, count in category_counts.items():
    print(f"{category}: {count}")

print("\nGenerated files:")
print(RAW_OUTPUT)
print(CLEANED_OUTPUT)

print("\nOriginal datasets were not modified.")

print("=" * 60)