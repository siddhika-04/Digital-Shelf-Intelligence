USE digital_shelf_intelligence;

-- =====================================================
-- DIGITAL SHELF INTELLIGENCE
-- FULL DATASET ANALYSIS
-- Dataset: Amazon Beauty Product Catalogue
-- =====================================================


-- 1. TABLE RECORD COUNT

SELECT
    COUNT(*) AS total_records
FROM products_full;


-- 2. DATA QUALITY OVERVIEW

SELECT
    COUNT(*) AS total_products,
    SUM(missing_brand = 1) AS missing_brands,
    SUM(missing_price = 1) AS missing_prices,
    SUM(invalid_price = 1) AS invalid_prices,
    SUM(missing_title = 1) AS missing_titles,
    SUM(missing_description = 1) AS missing_descriptions,
    SUM(price_numeric IS NOT NULL) AS products_with_numeric_price,
    ROUND(AVG(price_numeric), 2) AS average_price
FROM products_full;


-- 3. DUPLICATE ASIN VALIDATION

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT asin) AS unique_asins,
    SUM(asin IS NULL OR TRIM(asin) = '') AS missing_asins,
    (
        SELECT COALESCE(SUM(duplicate_count - 1), 0)
        FROM (
            SELECT COUNT(*) AS duplicate_count
            FROM products_full
            WHERE asin IS NOT NULL
              AND TRIM(asin) <> ''
            GROUP BY asin
            HAVING COUNT(*) > 1
        ) AS duplicates
    ) AS duplicate_records
FROM products_full;


-- 4. QUALITY ISSUE DISTRIBUTION

SELECT
    quality_issues_count,
    COUNT(*) AS product_count
FROM products_full
GROUP BY quality_issues_count
ORDER BY quality_issues_count;


-- 5. ACTION PRIORITY ANALYSIS

SELECT
    CASE
        WHEN quality_issues_count >= 3 THEN 'High'
        WHEN quality_issues_count = 2 THEN 'Medium'
        ELSE 'Low'
    END AS action_priority,
    COUNT(*) AS product_count,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM products_full), 2
    ) AS percentage
FROM products_full
GROUP BY action_priority
ORDER BY
    CASE action_priority
        WHEN 'High' THEN 1
        WHEN 'Medium' THEN 2
        ELSE 3
    END;


-- 6. BRAND-LEVEL QUALITY ANALYSIS

SELECT
    brand,
    COUNT(*) AS total_products,
    ROUND(AVG(quality_issues_count), 2) AS avg_quality_issues,
    SUM(quality_issues_count >= 3) AS high_priority_products,
    ROUND(
        SUM(quality_issues_count >= 3) * 100.0 /
        COUNT(*), 2
    ) AS high_priority_percentage
FROM products_full
WHERE brand IS NOT NULL
  AND TRIM(brand) <> ''
GROUP BY brand
HAVING COUNT(*) >= 10
ORDER BY
    high_priority_percentage DESC,
    avg_quality_issues DESC;


-- 7. PRICE SEGMENT ANALYSIS

SELECT
    CASE
        WHEN price_numeric < 10 THEN 'Under $10'
        WHEN price_numeric < 25 THEN '$10-$24.99'
        WHEN price_numeric < 50 THEN '$25-$49.99'
        WHEN price_numeric < 100 THEN '$50-$99.99'
        ELSE '$100+'
    END AS price_segment,
    COUNT(*) AS product_count,
    ROUND(AVG(price_numeric), 2) AS average_price
FROM products_full
WHERE price_numeric IS NOT NULL
GROUP BY price_segment
ORDER BY MIN(price_numeric);


-- 8. LISTING QUALITY DISTRIBUTION

SELECT
    listing_quality,
    COUNT(*) AS product_count,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM products_full), 2
    ) AS percentage
FROM products_full
GROUP BY listing_quality
ORDER BY product_count DESC;


-- 9. MISSING IMAGE URL ANALYSIS

SELECT
    COUNT(*) AS total_products,
    SUM(
        imageURL IS NULL OR TRIM(imageURL) = ''
    ) AS missing_image_urls,
    ROUND(
        100.0 * SUM(
            imageURL IS NULL OR TRIM(imageURL) = ''
        ) / COUNT(*), 2
    ) AS missing_image_percentage
FROM products_full;


-- 10. BRAND MISSING-FLAG VALIDATION

SELECT
    SUM(missing_brand = 1) AS flagged_missing_brand,

    SUM(
        brand IS NULL OR TRIM(brand) = ''
    ) AS actually_empty_brand,

    SUM(
        missing_brand = 0
        AND (brand IS NULL OR TRIM(brand) = '')
    ) AS false_negative_flags,

    SUM(
        missing_brand = 1
        AND brand IS NOT NULL
        AND TRIM(brand) <> ''
    ) AS false_positive_flags

FROM products_full;


-- =====================================================
-- END OF ANALYSIS
-- =====================================================