# Stage 01 — Existing Dataset Audit

## 1. Objective
To inspect the existing MySQL database and validate the structure, sample records, and product-level information before implementing additional analytical features.

## 2. Database Details

- Database: `amazon_customer_feedback`
- Table: `amazon_feedback`
- Total columns: 16
- Total review records: 661,373

## 3. Dataset Validation

| Metric | Count |
|---|---:|
| Total records | 661,373 |
| Unique product IDs | 255,229 |
| Unique product titles | 261,802 |

## 4. Table Schema

The `amazon_feedback` table contains:

1. review_id
2. category
3. market_place
4. customer_id
5. product_id
6. product_parent
7. product_title
8. star_rating
9. helpful_votes
10. total_votes
11. vine
12. verified_purchase
13. review_headline
14. review_body
15. review_date
16. sentiment

All 16 columns currently allow NULL values.

## 5. Sample Record Validation

A sample of 20 records was retrieved to inspect product identifiers, product titles, ratings, review headlines, and review content.

## 6. Initial Observations

- The dataset contains product identifiers, parent product identifiers, and product titles.
- The number of distinct product titles is higher than the number of distinct product IDs.
- No dedicated seller or manufacturer columns are available in the current table.
- Further investigation is required before implementing seller and manufacturer-level analysis.

## 7. Evidence

- `01_MySQL_Table_Schema.png`
- `02_Existing_Review_Sample.png`
- `03_Product_Count_Validation.png`

## 8. Outcome

The existing database structure and record counts have been inspected and validated. This audit establishes the baseline for the next stage of product-level data analysis.
