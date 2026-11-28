# Stage 02 — Product Identity Audit

## 1. Objective

To examine product identifiers and their relationships with product parent IDs across the five Amazon review categories. The objective is to assess product-level data consistency before implementing detailed product analytics.

## 2. Scope

The audit covers five categories:

- Beauty
- Books
- Ebook
- Electronics
- Grocery

The analysis uses the existing `amazon_feedback` table in the `amazon_customer_feedback` database.

## 3. Product Mapping Summary

| Category | Unique Product IDs | Products with One Parent ID | Products with Multiple Parent IDs |
|---|---:|---:|---:|
| Beauty | 48,074 | 48,074 | 0 |
| Books | 80,721 | 80,702 | 19 |
| Ebook | 6,992 | 6,991 | 1 |
| Electronics | 96,407 | 96,407 | 0 |
| Grocery | 23,157 | 23,149 | 8 |

## 4. Key Findings

- Product identifiers are available across all five categories.
- Most product IDs have a single associated product parent ID.
- A total of 28 product IDs were identified with multiple parent ID mappings.
- Books recorded 19 such mappings, Grocery recorded 8, and Ebook recorded 1.
- Beauty and Electronics showed no multiple-parent mappings in this validation.

## 5. Data Quality Considerations

Multiple parent ID mappings require further investigation before using product parent IDs for product grouping.

The existing identifiers will be preserved. No automatic changes will be made to the original review records based solely on this audit.

## 6. Conclusion

The product identity audit provides an understanding of the available product-level identifiers and their mapping patterns. These findings will guide the design of product-level analytics and help avoid incorrect product grouping in subsequent stages.
