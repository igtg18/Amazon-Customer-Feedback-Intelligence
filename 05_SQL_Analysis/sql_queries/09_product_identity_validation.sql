
USE amazon_customer_feedback;

-- Stage 02: Product Identity Validation
-- Purpose: Identify product IDs associated with multiple parent IDs.

WITH cleaned_data AS (
    SELECT
        category,
        NULLIF(TRIM(product_id), '') AS clean_product_id,
        NULLIF(TRIM(product_parent), '') AS clean_parent_id
    FROM amazon_feedback
),

product_mapping AS (
    SELECT
        category,
        clean_product_id,
        COUNT(DISTINCT clean_parent_id) AS parent_id_count,
        COUNT(*) AS review_count
    FROM cleaned_data
    WHERE clean_product_id IS NOT NULL
    GROUP BY category, clean_product_id
)

SELECT
    category,
    COUNT(*) AS total_unique_products,
    SUM(parent_id_count = 1) AS products_with_one_parent,
    SUM(parent_id_count > 1) AS products_with_multiple_parents,
    SUM(review_count) AS total_reviews
FROM product_mapping
GROUP BY category
ORDER BY category;
