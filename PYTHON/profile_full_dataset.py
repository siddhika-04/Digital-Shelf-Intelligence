import gzip
import json
import math
from pathlib import Path
from collections import Counter

# ==================================================
# DIGITAL SHELF INTELLIGENCE
# FULL DATASET PROFILING
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

FILE_PATH = (
    PROJECT_ROOT
    / "DATA"
    / "RAW"
    / "meta_All_Beauty.json.gz"
)

print("=" * 60)
print("DIGITAL SHELF INTELLIGENCE")
print("FULL DATASET PROFILE")
print("=" * 60)

if not FILE_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {FILE_PATH}")

total_records = 0
missing_counts = Counter()
brand_counts = Counter()
main_cat_counts = Counter()
asin_counts = Counter()
price_status = Counter()

price_values = []
missing_asin_count = 0


# ==================================================
# 1. PROFILE RAW DATASET
# ==================================================

print("\nReading original dataset...")

with gzip.open(FILE_PATH, "rt", encoding="utf-8") as file:

    for line_number, line in enumerate(file, start=1):

        if not line.strip():
            continue

        try:
            product = json.loads(line)

        except json.JSONDecodeError:
            print(f"Invalid JSON at line {line_number}")
            continue

        total_records += 1

        # Missing-value analysis
        for column, value in product.items():

            if (
                value is None
                or (isinstance(value, str) and not value.strip())
                or (isinstance(value, (list, dict)) and len(value) == 0)
            ):
                missing_counts[column] += 1

        # Brand analysis
        brand = product.get("brand")

        if isinstance(brand, str) and brand.strip():
            brand_counts[brand.strip()] += 1

        # Main category analysis
        main_cat = product.get("main_cat")

        if isinstance(main_cat, str) and main_cat.strip():
            main_cat_counts[main_cat.strip()] += 1

        # ASIN analysis
        asin = product.get("asin")

        if asin is None or not str(asin).strip():
            missing_asin_count += 1
        else:
            asin_counts[str(asin)] += 1

        # Price analysis
        price = product.get("price")

        if price is None or str(price).strip() == "":
            price_status["Missing"] += 1

        else:
            cleaned_price = (
                str(price)
                .replace("$", "")
                .replace(",", "")
                .strip()
            )

            try:
                numeric_price = float(cleaned_price)

                if math.isfinite(numeric_price) and numeric_price >= 0:
                    price_status["Valid"] += 1
                    price_values.append(numeric_price)
                else:
                    price_status["Invalid"] += 1

            except (ValueError, TypeError):
                price_status["Invalid"] += 1


# ==================================================
# 2. DISPLAY PROFILE RESULTS
# ==================================================

print("\n1. DATASET OVERVIEW")
print("Total Records:", f"{total_records:,}")

print("\n2. MISSING VALUES")

for column, count in sorted(missing_counts.items()):

    percentage = count / total_records * 100

    print(f"{column}: {count:,} ({percentage:.2f}%)")


print("\n3. ASIN ANALYSIS")

unique_asins = len(asin_counts)

duplicate_records = sum(
    count - 1
    for count in asin_counts.values()
    if count > 1
)

print("Unique ASINs:", f"{unique_asins:,}")
print("Duplicate ASIN Records:", f"{duplicate_records:,}")
print("Missing ASIN Records:", f"{missing_asin_count:,}")


print("\n4. PRICE ANALYSIS")

for status, count in price_status.items():

    percentage = count / total_records * 100

    print(f"{status}: {count:,} ({percentage:.2f}%)")

if price_values:

    print("Average Valid Price:", round(sum(price_values) / len(price_values), 2))
    print("Minimum Valid Price:", min(price_values))
    print("Maximum Valid Price:", max(price_values))


print("\n5. BRAND ANALYSIS")

print("Unique Brands:", f"{len(brand_counts):,}")
print("Top 10 Brands:")

for brand, count in brand_counts.most_common(10):
    print(f"{brand}: {count:,}")


print("\n6. MAIN CATEGORY ANALYSIS")

for category, count in main_cat_counts.most_common(15):
    print(f"{category}: {count:,}")


# ==================================================
# 3. COMPLETION
# ==================================================

print("\n" + "=" * 60)
print("FULL DATASET PROFILING COMPLETED")
print("=" * 60)