-- Remove old tables (this deletes their data)
DROP TABLE IF EXISTS fact_sales, dim_date, dim_category;

-- Dimension: drug categories (ATC codes)
CREATE TABLE dim_category (
    category_id SERIAL PRIMARY KEY,
    atc_code    VARCHAR(10) NOT NULL UNIQUE,
    description TEXT NOT NULL
);

-- Dimension: one row per calendar day
CREATE TABLE dim_date (
    date_id      SERIAL PRIMARY KEY,
    full_date    DATE NOT NULL UNIQUE,
    year         INT NOT NULL,
    quarter      INT NOT NULL,
    month        INT NOT NULL,
    month_name   VARCHAR(10) NOT NULL,
    weekday_name VARCHAR(10) NOT NULL
);

-- Fact: sales volume per day per category
CREATE TABLE fact_sales (
    date_id     INT NOT NULL REFERENCES dim_date(date_id),
    category_id INT NOT NULL REFERENCES dim_category(category_id),
    quantity    NUMERIC(10,2) NOT NULL,
    PRIMARY KEY (date_id, category_id)
);