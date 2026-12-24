-- Total sales per category
SELECT c.atc_code, c.description, SUM(f.quantity) AS total_sales
FROM fact_sales f
JOIN dim_category c ON c.category_id = f.category_id
GROUP BY c.atc_code, c.description
ORDER BY total_sales DESC;

-- Sales per year
SELECT d.year, SUM(f.quantity) AS total_sales
FROM fact_sales f
JOIN dim_date d ON d.date_id = f.date_id
GROUP BY d.year
ORDER BY d.year;

-- Sales per month
SELECT d.year, d.month_name AS month, SUM(f.quantity) AS total_sales
FROM fact_sales f
JOIN dim_date d ON d.date_id = f.date_id
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;

-- Best and worst weekday per category
WITH totals AS (
    SELECT c.atc_code, d.weekday_name, SUM(f.quantity) AS total_sales
    FROM fact_sales f
    JOIN dim_date d ON d.date_id = f.date_id
    JOIN dim_category c ON c.category_id = f.category_id
    GROUP BY d.weekday_name, c.atc_code
), ranked AS (
    SELECT atc_code, weekday_name, total_sales,
           RANK() OVER (PARTITION BY atc_code ORDER BY total_sales DESC) AS best_rank,
           RANK() OVER (PARTITION BY atc_code ORDER BY total_sales) AS worst_rank
    FROM totals
)
SELECT atc_code,
       MAX(CASE WHEN best_rank = 1 THEN weekday_name END) AS best_day,
       MAX(CASE WHEN worst_rank = 1 THEN weekday_name END) AS worst_day
FROM ranked
GROUP BY atc_code
ORDER BY atc_code;

-- Top 3 categories each year
WITH totalyear AS (
    SELECT c.atc_code, d.year, SUM(f.quantity) AS total_sales
    FROM fact_sales f
    JOIN dim_date d ON f.date_id = d.date_id
    JOIN dim_category c ON f.category_id = c.category_id
    GROUP BY d.year, c.atc_code
), rankedyear AS (
    SELECT atc_code, year, total_sales,
           RANK() OVER (PARTITION BY year ORDER BY total_sales DESC) AS rank
    FROM totalyear
)
SELECT year, rank, atc_code, total_sales
FROM rankedyear
WHERE rank <= 3
ORDER BY year, rank;

-- Month-over-month growth per category
WITH total AS (
    SELECT c.atc_code, d.year, d.month, SUM(f.quantity) AS total_sales
    FROM fact_sales f
    JOIN dim_date d ON f.date_id = d.date_id
    JOIN dim_category c ON f.category_id = c.category_id
    GROUP BY c.atc_code, d.year, d.month
), previous AS (
    SELECT atc_code, year, month, total_sales,
           LAG(total_sales) OVER (PARTITION BY atc_code ORDER BY year, month) AS prev_month
    FROM total
)
SELECT atc_code, year, month, total_sales, prev_month,
       ROUND((total_sales - prev_month) / NULLIF(prev_month, 0) * 100, 1) AS growth_pct
FROM previous
ORDER BY atc_code, year, month;
