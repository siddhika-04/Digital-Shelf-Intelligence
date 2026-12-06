import csv
import mysql.connector
from decimal import Decimal
from getpass import getpass

CSV_FILE = (
    r"C:\Users\DELL\OneDrive\Desktop\DIGITAL -SHELF-INT"
    r"\DATA\CLEANED\full_dataset\cleaned_products_full.csv"
)

BOOLEAN_COLUMNS = {
    "missing_brand",
    "missing_price",
    "invalid_price",
    "missing_title",
    "missing_description"
}

INTEGER_COLUMNS = {
    "title_length",
    "description_length",
    "quality_issues_count"
}

COLUMNS = [
    "category", "tech1", "description", "fit", "title",
    "also_buy", "tech2", "brand", "feature", "`rank`",
    "also_view", "details", "main_cat", "similar_item",
    "date", "price", "asin", "imageURL", "imageURLHighRes",
    "brand_original", "price_original", "price_numeric",
    "missing_brand", "missing_price", "invalid_price",
    "missing_title", "missing_description", "title_length",
    "description_length", "quality_issues_count", "listing_quality"
]

def convert_value(column, value):
    if value is None or value.strip() == "":
        return None

    value = value.strip()

    if column in BOOLEAN_COLUMNS:
        return 1 if value.lower() in ("true", "1") else 0

    if column == "price_numeric":
        return Decimal(value)

    if column in INTEGER_COLUMNS:
        return int(value)

    return value


print("Connecting to MySQL...")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("Enter MySQL password: "),
    database="digital_shelf_intelligence"
)

cursor = connection.cursor()

insert_query = (
    "INSERT INTO products_full ("
    + ", ".join(COLUMNS)
    + ") VALUES ("
    + ", ".join(["%s"] * len(COLUMNS))
    + ")"
)

total_inserted = 0
batch = []

try:
    with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError("CSV header could not be read.")

        expected_columns = [c.replace("`", "") for c in COLUMNS]

        if reader.fieldnames != expected_columns:
            raise ValueError(
                "CSV columns do not match the expected table columns."
            )

        for row in reader:
            values = tuple(
                convert_value(column.replace("`", ""), row[column.replace("`", "")])
                for column in expected_columns
            )

            batch.append(values)

            if len(batch) == 500:
                cursor.executemany(insert_query, batch)
                connection.commit()
                total_inserted += len(batch)
                batch.clear()
                print(f"Inserted: {total_inserted}")

        if batch:
            cursor.executemany(insert_query, batch)
            connection.commit()
            total_inserted += len(batch)

    print("\nImport completed successfully!")
    print("Total rows inserted:", total_inserted)

except Exception as error:
    connection.rollback()
    print("\nImport failed:", error)

finally:
    cursor.close()
    connection.close()