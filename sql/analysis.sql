-- Food Delivery Operations & Customer Analytics
-- Assumes the CSV has been loaded into a table named food_delivery.

-- 1. Overall KPIs
SELECT
    COUNT(DISTINCT order_id) AS orders,
    COUNT(DISTINCT customer_id) AS customers,
    COUNT(DISTINCT restaurant_id) AS restaurants,
    ROUND(SUM(order_value), 2) AS gross_order_value,
    ROUND(SUM(net_revenue), 2) AS net_revenue,
    ROUND(AVG(order_value), 2) AS avg_order_value,
    ROUND(AVG(delivery_time_min), 2) AS avg_delivery_time_min,
    ROUND(AVG(rating), 2) AS avg_rating,
    ROUND(100.0 * AVG(CASE WHEN order_status = 'Cancelled' THEN 1.0 ELSE 0.0 END), 2) AS cancellation_rate_pct
FROM food_delivery;

-- 2. City performance
SELECT
    city,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(net_revenue), 2) AS revenue,
    ROUND(AVG(order_value), 2) AS avg_order_value,
    ROUND(AVG(delivery_time_min), 2) AS avg_delivery_time,
    ROUND(AVG(rating), 2) AS avg_rating
FROM food_delivery
GROUP BY city
ORDER BY revenue DESC;

-- 3. Peak ordering hours
SELECT
    HOUR(order_time) AS order_hour,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(net_revenue), 2) AS revenue,
    ROUND(AVG(delivery_time_min), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY HOUR(order_time)
ORDER BY orders DESC;

-- 4. Food-category performance
SELECT
    food_category,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(net_revenue), 2) AS revenue,
    ROUND(AVG(order_value), 2) AS avg_order_value,
    ROUND(AVG(rating), 2) AS avg_rating
FROM food_delivery
GROUP BY food_category
ORDER BY revenue DESC;

-- 5. Traffic impact on operations
SELECT
    traffic_condition,
    COUNT(*) AS orders,
    ROUND(AVG(delivery_time_min), 2) AS avg_delivery_time,
    ROUND(AVG(rating), 2) AS avg_rating,
    ROUND(AVG(delivery_distance_km), 2) AS avg_distance_km
FROM food_delivery
GROUP BY traffic_condition
ORDER BY avg_delivery_time DESC;

-- 6. Weather impact
SELECT
    weather_condition,
    COUNT(*) AS orders,
    ROUND(AVG(delivery_time_min), 2) AS avg_delivery_time,
    ROUND(AVG(rating), 2) AS avg_rating
FROM food_delivery
GROUP BY weather_condition
ORDER BY avg_delivery_time DESC;

-- 7. Delivery method comparison
SELECT
    delivery_method,
    COUNT(*) AS orders,
    ROUND(AVG(delivery_time_min), 2) AS avg_delivery_time,
    ROUND(AVG(rating), 2) AS avg_rating,
    ROUND(AVG(delivery_distance_km), 2) AS avg_distance_km
FROM food_delivery
GROUP BY delivery_method
ORDER BY orders DESC;

-- 8. Distance vs delivery time
SELECT
    CASE
        WHEN delivery_distance_km <= 2 THEN '0-2 km'
        WHEN delivery_distance_km <= 4 THEN '2-4 km'
        WHEN delivery_distance_km <= 6 THEN '4-6 km'
        WHEN delivery_distance_km <= 8 THEN '6-8 km'
        ELSE '8+ km'
    END AS distance_band,
    COUNT(*) AS orders,
    ROUND(AVG(delivery_time_min), 2) AS avg_delivery_time,
    ROUND(AVG(rating), 2) AS avg_rating
FROM food_delivery
GROUP BY distance_band
ORDER BY MIN(delivery_distance_km);

-- 9. Customer experience by delivery-time band
SELECT
    CASE
        WHEN delivery_time_min < 20 THEN '<20 min'
        WHEN delivery_time_min < 30 THEN '20-30 min'
        WHEN delivery_time_min < 40 THEN '30-40 min'
        WHEN delivery_time_min < 50 THEN '40-50 min'
        ELSE '50+ min'
    END AS delivery_time_band,
    COUNT(*) AS orders,
    ROUND(AVG(rating), 2) AS avg_rating
FROM food_delivery
GROUP BY delivery_time_band
ORDER BY MIN(delivery_time_min);

-- 10. Cancellation analysis
SELECT
    order_status,
    COUNT(*) AS orders,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS pct_of_orders,
    ROUND(AVG(order_value), 2) AS avg_order_value
FROM food_delivery
GROUP BY order_status
ORDER BY orders DESC;

-- 11. Day-of-week performance
SELECT
    DAYNAME(order_time) AS day_of_week,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(net_revenue), 2) AS revenue,
    ROUND(AVG(delivery_time_min), 2) AS avg_delivery_time,
    ROUND(AVG(rating), 2) AS avg_rating
FROM food_delivery
GROUP BY DAYNAME(order_time), DAYOFWEEK(order_time)
ORDER BY DAYOFWEEK(order_time);

-- 12. High-volume operational periods
SELECT
    city,
    HOUR(order_time) AS order_hour,
    COUNT(*) AS orders,
    ROUND(AVG(delivery_time_min), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY city, HOUR(order_time)
HAVING COUNT(*) >= 100
ORDER BY orders DESC;
