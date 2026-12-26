# Pharma Sales Analysis

Which drug categories sell the most, and when? A personal project on public data.

**Data:** [Pharma Sales Data](https://www.kaggle.com/datasets/milanzdravkovic/pharma-sales-data) by Milan Zdravkovic. One pharmacy, January 2014 to October 2019, 8 drug categories.

## Dashboard
![Dashboard overview](overview.png)

3 pages in Power BI: Overview, Categories and Trends.
[View as PDF](pharma-dashboard.pdf) or download the [Power BI file](pharma-dashboard.pbix).

## What I did
- Checked the pre-cleaned data, converted the date column and reshaped it with pandas
- Loaded it into a PostgreSQL star schema (`schema.sql`)
- Answered 5 questions in SQL (`analysis.sql`)
- Built the Power BI report with DAX measures, slicers and page navigation

## Findings
- **Top category:** N02BE is by far the biggest, about half of all sales.
- **Sales by year:** up 12% in 2015 and 11% in 2016, down 23% in 2017, up 18% in 2018. 2019 only runs to 8 October.
- **Weekdays:** Saturday is the best day for N02BE, M01AB and R06. Sunday is the worst for N02BA, N05B, N05C and R03.
- **Top 3 each year:** N02BE and N05B are always first and second. Third place was N02BA in 2014, M01AB in 2015 and R03 from 2016 on.
- **Monthly growth:** the biggest jumps were N05C in March 2018 (+250%, from 12 to 42), R03 in September 2014 (+211%, from 37 to 115) and R06 in March 2017 (+163%, from 38 to 100). N05C sells so little that small changes look huge.

## Forecast
Can a model predict monthly sales better than copying the same month last year?

- Built monthly totals from the daily file, because the monthly file shows January 2017 as almost empty
- Held out the last 12 months (October 2018 to September 2019) as a test
- Compared "same month last year" with Holt-Winters (no trend, multiplicative season)

**Result:** Holt-Winters did better on 5 categories (M01AE, N02BA, N05C, R03, R06), tied on M01AB, and lost on N02BE and N05B. The 12-month forecast uses the winner for each category (`data/forecast.csv`).

**Limit:** the settings and winners were picked using the same 12 test months, so real errors will probably be a bit higher.

## Next
API with FastAPI and Docker.