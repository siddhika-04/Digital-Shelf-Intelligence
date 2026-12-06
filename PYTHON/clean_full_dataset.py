import gzip
import json
import re
import math
from pathlib import Path

import pandas as pd


# ==================================================
# DIGITAL SHELF INTELLIGENCE
# FULL DATASET CLEANING PIPELINE
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT
    / "DATA"
    / "RAW"
    / "meta_All_Beauty.json.gz"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "DATA"
    / "CLEANED"
    / "full_dataset"
)

OUTPUT_FILE = OUTPUT_DIR / "cleaned_products_full.csv"


# ==================================================
# 1. HELPER FUNCTIONS
# ==================================================

def is_missing(value):

    if value is None:
        return True

    if isinstance(value, str):
        return value.strip() == ""

    if isinstance(value, (list, dict)):
        return len(value) == 0

    try:
        return bool(pd.isna(value))
    except (TypeError, ValueError):
        return False


def text_length(value):

    if is_missing(value):
        return 0

    if isinstance(value, list):
        text = " ".join(str(item) for item in value)

    elif isinstance(value, dict):
        text = json.dumps(value, ensure_ascii=False)

    else:
        text = str(value)

    return len(text.strip())


# ==================================================
# 2. CHECK INPUT FILE
# ==================================================

print("=" * 60)
print("DIGITAL SHELF INTELLIGENCE")
print("FULL DATASET CLEANING PIPELINE")
print("=" * 60)

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Original dataset not found: {INPUT_FILE}"
    )

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("\nOriginal dataset found successfully!")


# ==================================================
# 3. LOAD FULL DATASET
# ==================================================

print("\nLoading full dataset...")

records = []

with gzip.open(
    INPUT_FILE,
    "rt",
    encoding="utf-8"
) as file:

    for line_number, line in enumerate(file, start=1):

        line = line.strip()

        if not line:
            continue

        try:
            records.append(json.loads(line))

        except json.JSONDecodeError:
            print(
                f"Warning: Invalid JSON at line {line_number}"
            )


df = pd.DataFrame(records)

original_records = len(df)

print("\nDataset loaded successfully.")
print("Original records:", original_records)
print("Original columns:", len(df.columns))


# Validate required columns

required_columns = [
    "asin",
    "brand",
    "price",
    "title",
    "description"
]

missing_columns = [
    column
    for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Required columns missing: {missing_columns}"
    )


# ==================================================
# 4. STANDARDISE EMPTY VALUES
# ==================================================

print("\nStandardising empty values...")

for column in df.columns:

    df[column] = df[column].apply(
        lambda value: pd.NA if is_missing(value) else value
    )


# ==================================================
# 5. REMOVE DUPLICATE ASIN RECORDS
# ==================================================

print("\nChecking duplicate ASIN records...")

before_deduplication = len(df)

with_asin = df[df["asin"].notna()].drop_duplicates(
    subset=["asin"],
    keep="first"
)

without_asin = df[df["asin"].isna()]

df = pd.concat(
    [with_asin, without_asin],
    ignore_index=True
)

removed_records = before_deduplication - len(df)

print("Duplicate records removed:", removed_records)
print("Records after deduplication:", len(df))


# ==================================================
# 6. CLEAN BRAND VALUES
# ==================================================

print("\nCleaning brand values...")

df["brand_original"] = df["brand"]

invalid_brand_values = {
    "unknown",
    "n/a",
    "na",
    "none",
    "null",
    "not available"
}


def clean_brand(value):

    if is_missing(value):
        return pd.NA

    if isinstance(value, str):

        cleaned_value = value.strip()

        if cleaned_value.lower() in invalid_brand_values:
            return pd.NA

        return cleaned_value

    return value


df["brand"] = df["brand"].apply(clean_brand)


# ==================================================
# 7. CLEAN AND CONVERT PRICE
# ==================================================

print("Cleaning price values...")

df["price_original"] = df["price"]


def clean_price(value):

    if is_missing(value):
        return pd.NA

    try:

        price_text = str(value).strip()

        price_text = re.sub(r"[$,]", "", price_text)

        numeric_value = float(price_text)

        if not math.isfinite(numeric_value):
            return pd.NA

        if numeric_value < 0:
            return pd.NA

        return numeric_value

    except (ValueError, TypeError):
        return pd.NA


df["price_numeric"] = df["price"].apply(clean_price)


# ==================================================
# 8. CREATE DATA QUALITY FLAGS
# ==================================================

print("Creating data quality flags...")

df["missing_brand"] = df["brand"].apply(is_missing)

df["missing_price"] = df["price"].apply(is_missing)

df["invalid_price"] = (
    df["price"].apply(lambda value: not is_missing(value))
    & df["price_numeric"].isna()
)

df["missing_title"] = df["title"].apply(is_missing)

df["missing_description"] = (
    df["description"].apply(is_missing)
)


# ==================================================
# 9. CALCULATE TEXT LENGTHS
# ==================================================

print("Calculating text lengths...")

df["title_length"] = df["title"].apply(text_length)

df["description_length"] = (
    df["description"].apply(text_length)
)


# ==================================================
# 10. CALCULATE QUALITY ISSUE COUNT
# ==================================================

print("Calculating quality issue count...")

df["quality_issues_count"] = (
    df["missing_brand"].astype(int)
    + df["missing_price"].astype(int)
    + df["invalid_price"].astype(int)
    + df["missing_title"].astype(int)
    + df["missing_description"].astype(int)
)


# ==================================================
# 11. CLASSIFY LISTING QUALITY
# ==================================================

def classify_listing_quality(issue_count):

    if issue_count == 0:
        return "Complete"

    elif issue_count <= 2:
        return "Needs Review"

    else:
        return "High Data Gaps"


df["listing_quality"] = (
    df["quality_issues_count"].apply(
        classify_listing_quality
    )
)


# ==================================================
# 12. SAVE CLEANED DATASET
# ==================================================

print("\nSaving cleaned dataset...")

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)


# ==================================================
# 13. FINAL DATA QUALITY SUMMARY
# ==================================================

print("\n" + "=" * 60)
print("FULL DATASET CLEANING SUMMARY")
print("=" * 60)

print("Original records:", original_records)
print("Duplicate records removed:", removed_records)
print("Final cleaned records:", len(df))

print("\nDATA QUALITY FINDINGS")

quality_flags = [
    "missing_brand",
    "missing_price",
    "invalid_price",
    "missing_title",
    "missing_description"
]

for flag in quality_flags:

    count = int(df[flag].sum())

    percentage = (
        count / len(df) * 100
        if len(df) > 0
        else 0
    )

    print(
        f"{flag}: {count:,} ({percentage:.2f}%)"
    )


print("\nUNIQUE ASIN VALIDATION")

print(
    "Unique ASINs:",
    df["asin"].nunique()
)

print(
    "Missing ASINs:",
    df["asin"].isna().sum()
)


print("\nLISTING QUALITY DISTRIBUTION")

print(
    df["listing_quality"]
    .value_counts()
    .to_string()
)


print("\nQUALITY ISSUE DISTRIBUTION")

print(
    df["quality_issues_count"]
    .value_counts()
    .sort_index()
    .to_string()
)


print("\nCLEANED DATASET LOCATION")

print(OUTPUT_FILE)

print("\n" + "=" * 60)
print("CLEANING PIPELINE COMPLETED SUCCESSFULLY")
print("=" * 60)