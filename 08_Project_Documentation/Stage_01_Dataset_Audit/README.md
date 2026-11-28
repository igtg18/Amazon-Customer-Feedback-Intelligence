# Stage 01 — Existing Dataset Audit

## 1. Objective

To inspect the existing MySQL database, understand its table structure, and validate the available customer review and product information before implementing the enhanced analytical features.

## 2. Database Information

| Detail | Value |
|---|---|
| Database Name | `amazon_customer_feedback` |
| Table Name | `amazon_feedback` |
| Total Columns | 16 |
| Total Records | 661,373 |

## 3. Table Schema

The `amazon_feedback` table contains the following 16 columns:

| # | Column Name | Data Type |
|---|---|---|
| 1 | review_id | VARCHAR |
| 2 | category | VARCHAR |
| 3 | market_place | VARCHAR |
| 4 | customer_id | VARCHAR |
| 5 | product_id | VARCHAR |
| 6 | product_parent | VARCHAR |
| 7 | product_title | TEXT |
| 8 | star_rating | INT |
| 9 | helpful_votes | INT |
| 10 | total_votes | INT |
| 11 | vine | VARCHAR |
| 12 | verified_purchase | VARCHAR |
| 13 | review_headline | TEXT |
| 14 | review_body | TEXT |
| 15 | review_date | DATE |
| 16 | sentiment | VARCHAR |

All 16 columns currently allow NULL values.

## 4. Dataset Validation

The following SQL query was executed to validate the dataset:

```sql
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT product_id) AS unique_products,
    COUNT(DISTINCT product_title) AS unique_product_titles
FROM amazon_feedback;
```

### Validation Results

| Metric | Count |
|---|---:|
| Total Records | 661,373 |
| Unique Product IDs | 255,229 |
| Unique Product Titles | 261,802 |

## 5. Sample Review Inspection

A sample of 20 records was retrieved to inspect:

- Product categories
- Product IDs and parent IDs
- Product titles
- Star ratings
- Review headlines
- Review descriptions

## 6. Initial Observations

1. The database contains product identifiers, parent product identifiers, and product titles.
2. The number of unique product titles is higher than the number of unique product IDs.
3. The current table does not contain dedicated seller or manufacturer columns.
4. Product-level analysis can be explored using the available product identifiers and review information.
5. Additional data may be required to support seller and manufacturer-level analysis.

## 7. Evidence Screenshots

The following screenshots document the database audit:

- `01_MySQL_Table_Schema.png`
- `02_Existing_Review_Sample.png`
- `03_Product_Count_Validation.png`

## 8. Outcome

The existing database structure, available fields, sample review records, and product counts have been inspected.

This audit establishes the baseline for the next stage of product-level data investigation and the implementation of enhanced customer feedback intelligence features.
