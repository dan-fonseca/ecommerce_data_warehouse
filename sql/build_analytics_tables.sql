CREATE TABLE analytics.dim_customers AS (
    SELECT 
        customer_unique_id,
        customer_city,
        customer_state
    FROM 
        raw.customers
);

CREATE TABLE analytics.dim_products AS (
    SELECT 
        p.product_id,
        t.product_category_name_english AS product_category
    FROM 
        raw.products p
    LEFT JOIN 
        raw.product_category_name_translation t 
        ON p.product_category_name = t.product_category_name
);

CREATE TABLE analytics.fact_orders AS (
    WITH payment_agg AS (
        SELECT
            order_id,
            SUM(payment_value) AS total_payment_value
        FROM
            raw.order_payments
        GROUP BY
            order_id
    )
    SELECT 
        o.order_id,
        c.customer_unique_id,
        oi.product_id,
        o.order_purchase_timestamp AS order_date,
        p.total_payment_value AS total_price,
        oi.price AS item_price,
        oi.freight_value
    FROM 
        raw.orders o
    LEFT JOIN 
        raw.order_items oi ON o.order_id = oi.order_id
    LEFT JOIN 
        raw.customers c ON o.customer_id = c.customer_id
    LEFT JOIN 
        payment_agg p ON o.order_id = p.order_id
    WHERE 
        o.order_status = 'delivered'
);