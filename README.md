# DIGITAL SHELF INTELLIGENCE
### An End-to-End E-commerce Product Catalogue Intelligence Solution

**From Raw Product Data to Actionable Business Insights**

A data analytics project focused on identifying product catalogue data quality gaps, evaluating listing health, investigating brand-level inconsistencies, and prioritizing corrective actions using Python, SQL, MySQL, and Power BI.

---

## Project Overview

| Project Detail | Information |
|---|---|
| Project Domain | E-commerce Analytics |
| Project Type | End-to-End Data Analytics |
| Dataset | Amazon All Beauty Product Metadata |
| Raw Records | 32,892 |
| Cleaned Records | 32,488 |
| Duplicate ASIN Records Removed | 404 |
| Programming | Python |
| Data Processing | Pandas |
| Database | MySQL |
| Query Language | SQL |
| Visualization | Power BI |
| Analytical Measures | DAX |
| Dashboard Sections | 6 |

---

## 01. Business Problem

E-commerce businesses depend on accurate and complete product catalogue information.

However, product listings can contain missing brand names, invalid prices, incomplete descriptions, missing titles, and unavailable product images.

These inconsistencies can affect catalogue reliability, product discoverability, and the overall shopping experience.

Identifying and prioritizing such issues across thousands of product records requires a structured data analytics approach.

### Central Business Question

**How can an e-commerce business identify incomplete product listings, evaluate catalogue data quality, and prioritize corrective actions using data analytics?**

### Project Objectives

- Profile large-scale product catalogue data.
- Identify missing, duplicate, invalid, and inconsistent records.
- Clean and standardize product information.
- Develop product-level data quality indicators.
- Integrate processed data with MySQL.
- Perform SQL-based analytical investigations.
- Build interactive Power BI dashboards.
- Identify products requiring corrective action.
- Convert analytical findings into business recommendations.

---

## 02. End-to-End Project Architecture

The project follows a structured workflow, connecting data processing, database analysis, visualization, and business decision-making.

```mermaid
flowchart TD
    A["RAW DATA<br/>Amazon Beauty Metadata<br/>32,892 Records"]
    B["PYTHON DATA PROFILING"]
    C["DATA QUALITY INVESTIGATION"]
    D["PYTHON + PANDAS<br/>Data Cleaning"]
    E["DUPLICATE REMOVAL<br/>Standardization & Validation"]
    F["FEATURE ENGINEERING<br/>Quality Flags & Issue Counts"]
    G["CLEANED DATASET<br/>32,488 Records"]
    H["MYSQL DATABASE"]
    I["SQL ANALYSIS<br/>Validation & Investigation"]
    J["POWER BI DATA MODEL"]
    K["DAX MEASURES & KPIs"]
    L["INTERACTIVE DASHBOARD"]
    M["BUSINESS INSIGHTS"]
    N["PRIORITIZED RECOMMENDATIONS"]

    A --> B --> C --> D --> E --> F --> G
    G --> H --> I --> J --> K --> L --> M --> N

    classDef source fill:#eee5d8,stroke:#755d48,color:#30271f
    classDef process fill:#e6d8c4,stroke:#755d48,color:#30271f
    classDef output fill:#d9c4a8,stroke:#755d48,color:#30271f

    class A source
    class B,C,D,E,F,H,I,J,K process
    class G,L,M,N output
```

### Project Execution Sequence

| Phase | Activity | Result |
|---|---|---|
| 01 | Raw data profiling | Dataset structure and quality observations |
| 02 | Data investigation | Missing values, duplicates, and invalid records |
| 03 | Data cleaning | Standardized product dataset |
| 04 | Feature engineering | Quality flags and issue classifications |
| 05 | Database integration | Data stored in MySQL |
| 06 | SQL analysis | Validated records and analytical findings |
| 07 | Power BI development | Interactive dashboard |
| 08 | Business interpretation | Corrective action recommendations |

---

## 03. Dataset Overview

**Dataset:** Amazon All Beauty Product Metadata

The dataset contains product-level information, including:

- ASIN
- Brand
- Product title
- Product description
- Product price
- Category
- Product image URLs

### Dataset Transformation

| Metric | Records |
|---|---:|
| Original Raw Records | 32,892 |
| Duplicate ASIN Records Removed | 404 |
| Final Cleaned Records | 32,488 |
| Unique ASINs After Cleaning | 32,488 |

The original raw and complete cleaned datasets are kept outside the public repository because of their size.

Representative samples are provided in `DATA/SAMPLES/`.

---

## 04. Data Cleaning & Preparation

Python and Pandas were used to transform the compressed JSON Lines dataset into a structured analytical dataset.

### Data Processing Flowchart

```mermaid
flowchart TD
    A["Load Compressed JSONL Dataset"]
    B["Inspect Dataset Structure"]
    C["Identify Missing & Empty Values"]
    D["Investigate Duplicate ASINs"]
    E["Standardize Brand Values"]
    F["Clean & Convert Price Values"]
    G["Validate Product Attributes"]
    H["Generate Data Quality Flags"]
    I["Calculate Quality Issue Count"]
    J["Classify Listing Quality"]
    K["Export Cleaned CSV"]

    A --> B --> C --> D --> E --> F --> G --> H --> I --> J --> K

    classDef start fill:#eee5d8,stroke:#755d48,color:#30271f
    classDef process fill:#e6d8c4,stroke:#755d48,color:#30271f
    classDef finish fill:#d9c4a8,stroke:#755d48,color:#30271f

    class A start
    class B,C,D,E,F,G,H,I,J process
    class K finish
```

### Cleaning Activities

- Read compressed JSON Lines data.
- Standardized missing and empty values.
- Cleaned brand names and handled placeholder values.
- Preserved original brand values for comparison.
- Converted price values into numeric format.
- Identified missing, invalid, and negative prices.
- Preserved original price values for investigation.
- Removed duplicate ASIN records.
- Calculated title and description lengths.
- Generated product-level data quality flags.
- Calculated total quality issues per product.

### Data Quality Flags

| Flag | Description |
|---|---|
| `missing_brand` | Missing brand information |
| `missing_price` | Missing product price |
| `invalid_price` | Invalid price values |
| `missing_title` | Missing product title |
| `missing_description` | Missing product description |

### Listing Quality Classification

| Classification | Condition |
|---|---|
| Complete | 0 quality issues |
| Needs Review | 1–2 quality issues |
| High Data Gaps | More than 2 quality issues |

---

## 05. Database Integration & SQL Analysis

The cleaned dataset was integrated into MySQL for structured storage, validation, and analytical querying.

### SQL Workflow

```mermaid
flowchart LR
    A["Cleaned CSV"]
    B["MySQL Database"]
    C["Record Validation"]
    D["ASIN & Duplicate Checks"]
    E["Data Quality Queries"]
    F["Brand & Price Analysis"]
    G["Analytical Results"]

    A --> B --> C --> D --> E --> F --> G

    classDef source fill:#eee5d8,stroke:#755d48,color:#30271f
    classDef process fill:#e6d8c4,stroke:#755d48,color:#30271f
    classDef output fill:#d9c4a8,stroke:#755d48,color:#30271f

    class A source
    class B,C,D,E,F process
    class G output
```

### SQL Analysis Includes

- Total record validation.
- Unique ASIN validation.
- Duplicate record investigation.
- Missing brand analysis.
- Missing and invalid price analysis.
- Listing quality distribution.
- Brand-level data quality analysis.
- Price range analysis.
- Product-level quality issue investigation.

**SQL File:** `SQL/02_full_dataset_analysis.sql`

---

## 06. Key Analytical Findings

Analysis of the final cleaned dataset produced the following findings.

### A. Overall Listing Quality

| Listing Classification | Product Count | Percentage |
|---|---:|---:|
| Complete | 6,343 | 19.52% |
| Needs Review | 15,009 | 46.20% |
| High Data Gaps | 11,136 | 34.28% |
| **Total** | **32,488** | **100%** |

**Key Insight:** Only 19.52% of the analyzed listings fall into the Complete category. The remaining listings have at least one identified quality issue.

### B. Attribute-Level Data Quality

| Data Quality Issue | Affected Records |
|---|---:|
| Missing Brand | 15,653 |
| Missing Price | 21,140 |
| Invalid Price | 175 |
| Missing Title | 1 |
| Missing Description | 17,656 |
| Missing Image URL | 16,147 |

**Key Insight:** Missing prices and descriptions represent significant catalogue data gaps requiring attention.

*Individual issue counts can overlap because one product may contain multiple data quality issues.*

### C. Price Analysis

The average available numeric product price is approximately **$28.14**.

| Price Range | Product Count | Average Price |
|---|---:|---:|
| Under $10 | 3,493 | $6.49 |
| $10–$24.99 | 4,167 | $16.57 |
| $25–$49.99 | 2,220 | $35.30 |
| $50–$99.99 | 904 | $69.50 |
| $100+ | 389 | $209.58 |

**Key Insight:** Price distribution provides an overview of the available product price segments and supports further catalogue investigation.

---

## 07. Product Quality Score (PQS)

A custom Product Quality Score was developed to evaluate the completeness of five important product attributes.

### Attributes Evaluated

1. Product image
2. Brand
3. Price
4. Product description
5. Product title

### Calculation

```text
PQS = 100 - (Number of Missing or Invalid Attributes × 20)
```

Each missing or invalid attribute reduces the score by 20 points.

| PQS | Interpretation |
|---|---|
| 100 | All five attributes available |
| 80 | One attribute missing or invalid |
| 60 | Two attributes missing or invalid |
| 40 | Three attributes missing or invalid |
| 20 | Four attributes missing or invalid |
| 0 | All five attributes missing or invalid |

**Important:** PQS is a project-defined analytical indicator, not an official Amazon metric.

PQS is separate from `quality_issues_count`. The Python listing classification uses five quality flags, while PQS also considers missing product images.

---

## 08. Action Priority Framework

Products are assigned a priority according to their total quality issue count.

| Priority | Condition | Suggested Action |
|---|---|---|
| High | 3 or more issues | Prioritize corrective action |
| Medium | Exactly 2 issues | Schedule data review |
| Low | 0–1 issues | Monitor and maintain |

This framework converts product-level data quality findings into an actionable review structure.

---

## 09. Power BI Dashboard — Complete Walkthrough

The dashboard contains six sections, each designed to answer a different analytical question.

### Dashboard Navigation

```mermaid
flowchart TD
    A["01<br/>WELCOME PAGE"]
    B["02<br/>CATALOGUE OVERVIEW"]
    C["03<br/>DATA QUALITY ANALYSIS"]
    D["04<br/>PRODUCT & BRAND INSIGHTS"]
    E["05<br/>BUSINESS ACTION PLAN"]
    F["06<br/>PRODUCT AUDIT PROFILE"]

    A --> B --> C --> D --> E --> F

    classDef page fill:#eee5d8,stroke:#755d48,color:#30271f
    classDef action fill:#d9c4a8,stroke:#755d48,color:#30271f

    class A,B,C,D,F page
    class E action
```

### PAGE 01 — Welcome Page

![Welcome Page](SCREENSHOTS/01_Welcome.png)

**Purpose:** Introduce the project and its analytical objective.

This page establishes the project identity, scope, and focus on product catalogue data quality.

**Questions answered:**
- What is Digital Shelf Intelligence?
- What business problem does it address?
- Which analytical tools are used?

**Analytical role:** Provides context before entering the detailed analysis.

### PAGE 02 — Catalogue Overview

![Catalogue Overview](SCREENSHOTS/02_Catalogue_Overview.png)

**Purpose:** Present the overall condition of the product catalogue.

This page provides a high-level summary of product records and listing quality distribution.

**Questions answered:**
- How many product records were analyzed?
- How are listings distributed across quality classifications?
- What does the overall catalogue condition look like?

**Analytical role:** Establishes the baseline for further investigation.

### PAGE 03 — Data Quality Analysis

![Data Quality Analysis](SCREENSHOTS/03_Data_Quality_Analysis.png)

**Purpose:** Investigate missing and invalid product attributes.

This page focuses on the major data quality gaps identified during preprocessing and analysis.

**Questions answered:**
- Which attributes have the most missing information?
- How frequently do invalid values occur?
- Where are the major catalogue completeness gaps?

**Analytical role:** Converts the overall catalogue condition into specific data quality findings.

### PAGE 04 — Product & Brand Insights

![Product & Brand Insights](SCREENSHOTS/04_Product_Brand_Insights.png)

**Purpose:** Explore product-level and brand-level patterns.

This page investigates brand-related inconsistencies and product information across the catalogue.

**Questions answered:**
- Which brands show data quality inconsistencies?
- How does product information vary across brands?
- What patterns appear across available product and price information?

**Analytical role:** Helps investigate where catalogue quality issues may be concentrated.

### PAGE 05 — Business Action Plan

![Business Action Plan](SCREENSHOTS/05_Business_Action_Plan.png)

**Purpose:** Translate analytical findings into prioritized corrective actions.

This page uses quality issue counts and action priority classifications to highlight listings requiring attention.

**Questions answered:**
- Which listings should be reviewed first?
- Which products have the highest number of quality issues?
- What corrective actions should be prioritized?

**Analytical role:** Connects analytical findings with business action.

### PAGE 06 — Product Audit Profile

![Product Audit Profile](SCREENSHOTS/06_Product_Audit_Profile.png)

**Purpose:** Provide detailed product-level quality inspection.

This page allows individual product records to be examined through their available attributes and quality indicators.

**Questions answered:**
- What information is available for a selected product?
- Which attributes are missing or invalid?
- What is the product's quality score?
- What action priority does the product receive?

**Analytical role:** Supports detailed investigation after catalogue-level analysis.

### Dashboard Capabilities

- Interactive filtering and slicers.
- Catalogue-level KPIs.
- Listing quality classification.
- Missing and invalid attribute analysis.
- Brand-level data quality investigation.
- Price distribution analysis.
- Product Quality Score.
- Action priority classification.
- Product-level audit information.
- Business-focused recommendations.

**Power BI File:** `POWERBI/Digital_Shelf_Intelligence.pbix`

---

## 10. Python Scripts

The `PYTHON/` directory contains the scripts used throughout the project.

| Script | Purpose |
|---|---|
| `profile_full_dataset.py` | Profiles the complete raw dataset |
| `clean_full_dataset.py` | Cleans and prepares the full catalogue |
| `compare_duplicate_asins.py` | Investigates duplicate ASIN records |
| `create_github_samples.py` | Creates representative raw and cleaned samples |
| `import_full_dataset_to_mysql.py` | Imports the cleaned dataset into MySQL |
| `test_mysql_connection.py` | Tests MySQL database connectivity |

---

## 11. Sample Data

The `DATA/SAMPLES/` directory contains representative raw and cleaned records.

| File | Description |
|---|---|
| `raw_sample.jsonl` | Representative records from the raw dataset |
| `cleaned_sample.csv` | Corresponding cleaned product records |

The samples contain 45 matched product records:

| Listing Classification | Sample Records |
|---|---:|
| Complete | 15 |
| Needs Review | 15 |
| High Data Gaps | 15 |
| **Total** | **45** |

These samples demonstrate how raw product information is transformed into structured, quality-classified records.

---

## 12. Business Recommendations

Based on the analytical findings, the following actions are recommended.

**1. Improve Missing Product Information**

Prioritize listings with missing brand names, prices, titles, and descriptions.

**2. Validate Product Pricing**

Investigate invalid price values and introduce validation checks before product information is published.

**3. Improve Product Image Availability**

Identify listings with missing image URLs and prioritize image information updates.

**4. Review High-Priority Listings**

Focus on products with three or more quality issues.

**5. Monitor Brand-Level Data Quality**

Track recurring brand-related inconsistencies to identify areas requiring better catalogue data management.

**6. Establish Continuous Quality Monitoring**

Use periodic data quality checks and dashboard monitoring to track catalogue completeness over time.

---

## 13. Limitations & Future Scope

### Current Limitations

- The project focuses on product catalogue metadata rather than transactional or sales data.
- Actual revenue loss, conversion impact, and sales performance cannot be measured using the available dataset.
- PQS is a custom analytical indicator.
- The analysis reflects the available dataset and does not represent real-time marketplace conditions.

### Future Enhancements

- Automate periodic catalogue quality checks.
- Develop an automated data quality monitoring pipeline.
- Introduce advanced anomaly detection for product attributes.
- Integrate additional product categories.
- Explore predictive models to identify listings at risk of poor data completeness.
- Connect Power BI to regularly refreshed data.

---

## 14. Repository Structure

```text
DIGITAL-SHELF-INTELLIGENCE/
│
├── DATA/
│   └── SAMPLES/
│       ├── raw_sample.jsonl
│       └── cleaned_sample.csv
│
├── PYTHON/
│   ├── profile_full_dataset.py
│   ├── clean_full_dataset.py
│   ├── compare_duplicate_asins.py
│   ├── create_github_samples.py
│   ├── import_full_dataset_to_mysql.py
│   └── test_mysql_connection.py
│
├── SQL/
│   └── 02_full_dataset_analysis.sql
│
├── POWERBI/
│   └── Digital_Shelf_Intelligence.pbix
│
├── SCREENSHOTS/
│   ├── 01_Welcome.png
│   ├── 02_Catalogue_Overview.png
│   ├── 03_Data_Quality_Analysis.png
│   ├── 04_Product_Brand_Insights.png
│   ├── 05_Business_Action_Plan.png
│   └── 06_Product_Audit_Profile.png
│
├── DEMO/
│   └── Digital_Shelf_Intelligence_Demo_Synced.mp4
│
├── .gitignore
├── Ivory_Mocha_Theme.json
└── README.md
```

The original raw dataset and complete cleaned dataset are kept outside the public repository because of their size.

---

## 15. Project Demo

A synchronized screen recording demonstrating the Power BI dashboard and its analytical sections is available in:

`DEMO/Digital_Shelf_Intelligence_Demo_Synced.mp4`

---

## 16. Key Learnings

Through this project, I gained practical experience in:

- Processing large-scale JSON Lines datasets.
- Data profiling and preprocessing using Python.
- Handling missing, duplicate, and invalid data.
- Developing product-level data quality indicators.
- Integrating Python workflows with MySQL.
- Writing SQL queries for validation and analysis.
- Developing interactive Power BI dashboards.
- Creating DAX measures and business-focused KPIs.
- Translating analytical findings into actionable recommendations.
- Structuring an end-to-end analytics project for professional presentation.

---

## Project Information

**Project Name:** Digital Shelf Intelligence  
**Domain:** E-commerce Data Analytics  
**Project Type:** End-to-End Data Analytics  
**Tools:** Python, Pandas, MySQL, SQL, Power BI, DAX  

**Developed as a portfolio project to demonstrate practical data analytics, data quality assessment, SQL analysis, and business intelligence skills.**