SELECT
    o.order_id,
    o.customer_id,
    c.customer_city,
    c.customer_state,
    o.order_status,
    o.purchased_at,
    o.delivered_at,
    o.estimated_delivery_at,
    DATE_DIFF('day', o.purchased_at, o.delivered_at) AS delivery_days,
    DATE_DIFF('day', o.purchased_at, o.estimated_delivery_at) AS estimated_days,
    SUM(i.price) AS total_price,
    SUM(i.freight_value) AS total_freight,
    SUM(i.price + i.freight_value) AS total_revenue,
    COUNT(i.order_item_id) AS total_items
FROM main_silver.stg_orders o
LEFT JOIN main_silver.stg_customers c ON o.customer_id = c.customer_id
LEFT JOIN main_silver.stg_order_items i ON o.order_id = i.order_id
GROUP BY ALL