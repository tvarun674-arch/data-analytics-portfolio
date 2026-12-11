SELECT region, SUM(revenue) AS revenue, COUNT(*) AS orders FROM `YOUR_PROJECT.analytics.orders` GROUP BY region ORDER BY revenue DESC;
SELECT DATE_TRUNC(order_date, MONTH) AS month, SUM(revenue) AS revenue FROM `YOUR_PROJECT.analytics.orders` GROUP BY month ORDER BY month;
