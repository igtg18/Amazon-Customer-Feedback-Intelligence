# Stage 03 — Product, Brand & Manufacturer Data Audit

## 1. Objective

This stage evaluates the availability, completeness, consistency and reliability of product-related information in the Amazon customer feedback dataset.

The audit focuses on product identifiers, product titles, product-parent relationships, and the feasibility of seller, brand and manufacturer-level analysis.

## 2. Dataset Scope

- Database: `amazon_customer_feedback`
- Table: `amazon_feedback`
- Total records: 661,373
- Categories: Beauty, Books, Ebook, Electronics and Grocery
- Columns: 16

## 3. Key Audit Findings

### 3.1 Product and Business Fields

The existing feedback table contains product identifiers and product-related fields, but does not contain dedicated seller, brand or manufacturer columns.

### 3.2 Product Title Quality

The audit identified significant missing or unusable product-title values:

| Category | Missing / blank titles |
|---|---:|
| Beauty | 32 |
| Books | 10 |
| Ebook | 100,000 |
| Electronics | 7 |
| Grocery | 179,918 |

Product-title values also showed inconsistencies. Some inspected values resembled review headlines rather than reliable product names.

### 3.3 Product ID and Title Consistency

The audit found product IDs associated with multiple title values. For example, one inspected Beauty product ID had 266 distinct title values across 320 reviews.

This indicates that product titles should not be treated as a consistently reliable product-name source without further validation.

### 3.4 Product and Parent ID Relationships

The audit examined product-to-parent ID relationships and identified cases where multiple product IDs were associated with a parent ID.

It also identified 19 Books product IDs associated with multiple parent IDs.

One investigated product ID had 27 reviews under one parent ID and one review under another parent ID.

### 3.5 Identifier Formatting

Product IDs and parent IDs were stored with surrounding double quotation marks in the inspected records.

The standardization check showed that removing these quotation marks did not change the distinct identifier counts.

## 4. Business-Level Analysis Limitations

The current dataset does not provide verified seller, brand or manufacturer information.

Therefore:
- Seller-level analysis cannot be performed directly from the existing table.
- Brand-level analysis requires verified brand information.
- Manufacturer-level analysis requires verified manufacturer information.
- Parent IDs must not be assumed to represent brands or manufacturers.

Additional verified product information will be needed to support these analyses.

## 5. Conclusion

Stage 03 identified important data-quality and product-identity limitations in the Amazon feedback dataset.

Product identifiers provide a useful starting point for product-level analysis, but product titles and parent relationships require validation. Seller, brand and manufacturer analysis will require additional verified data sources.

## 6. Supporting Evidence

The `Screenshots` folder contains the 27 SQL query result screenshots from this audit.

The database enhancement work will be documented separately in Stage 04.
