# Stage 04 — Database Enhancement

## 1. Objective

This stage focuses on evaluating and preparing the existing Amazon Customer Feedback database for structured product-level and business-level analysis.

The objective is to identify data-quality limitations, validate product identifiers and relationships, and define the requirements for an enhanced database structure.

The original customer feedback records will be preserved.

## 2. Audit Scope

The database investigation covered:

- Product ID and product title relationships
- Product title availability and consistency
- Product ID and parent ID mappings
- Product-parent relationship validation
- Category-wise product data completeness
- Feasibility of seller, brand and manufacturer analysis

## 3. Key Findings

### 3.1 Product and Business Information

The existing `amazon_feedback` table contains 16 columns. It does not include dedicated fields for:

- Seller information
- Brand information
- Manufacturer information

Therefore, seller-, brand- and manufacturer-level analysis requires additional verified data sources.

### 3.2 Product Title Quality

The audit identified significant product-title completeness and consistency issues.

Some categories contain many missing or blank product titles. Certain product IDs are also associated with multiple title values, including values that resemble review headlines.

Product titles must therefore be validated before being used as reliable product names.

### 3.3 Product and Parent ID Relationships

The audit identified product IDs associated with multiple parent IDs in the Books category.

A total of 19 Books product IDs were identified with multiple parent ID mappings.

### 3.4 Detailed Investigation

The most affected product identified was:

- Product ID: `1607747308`
- Total reviews: 28
- Distinct parent IDs: 2

The review distribution was:

| Parent ID | Review count | Average rating |
|---|---:|---:|
| 1607747308 | 27 | 3.70 |
| 839269769 | 1 | Not available |

This demonstrates a parent-ID mapping inconsistency that requires further validation.

## 4. Database Enhancement Requirements

Based on the audit findings, the planned database enhancements include:

- A structured product master data table
- Validated product ID mapping
- Reliable product title management
- Verified brand and manufacturer information
- Seller information and product-seller relationships
- Database validation and integration

No seller, brand or manufacturer identities will be inferred from product IDs or parent IDs.

## 5. Data Integrity Approach

- Preserve the original customer feedback records.
- Retain the original product identifiers.
- Validate product and parent ID relationships before mapping.
- Use verified sources for additional product metadata.
- Avoid treating parent IDs as brand or manufacturer identifiers.

## 6. Conclusion

The database audit identified important limitations in product identity, product-title quality and parent-ID relationships.

The existing feedback table provides a foundation for review and sentiment analysis, but additional verified product metadata is necessary to support reliable seller-, brand-, manufacturer- and product-level business insights.

The next implementation activities will focus on designing and validating the enhanced database structure.

## 7. Supporting Evidence

The `Screenshots` folder contains the SQL query result screenshots supporting this stage's investigation.

The SQL statements were executed in MySQL Workbench. They were not saved separately as a SQL script.
