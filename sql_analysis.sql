SELECT `year`,
       ROUND(AVG(cpi_yoy_pct), 2) AS avg_inflation,
       ROUND(AVG(fed_funds_rate), 2) AS avg_interest
FROM inflation_analytics.economic_indicators_final
GROUP BY `year`;
SELECT
    `year`,
    ROUND(AVG(cpi_yoy_pct), 2) AS avg_inflation,
    ROUND(AVG(unemployment_rate), 2) AS avg_unemployment
FROM inflation_analytics.economic_indicators_final
GROUP BY `year`
ORDER BY `year`;
SELECT
    `year`,
    ROUND(AVG(cpi_yoy_pct), 2) AS avg_inflation,
    ROUND(AVG(wti_oil_price), 2) AS avg_oil_price
FROM inflation_analytics.economic_indicators_final
GROUP BY `year`
ORDER BY `year`;
-- Top 5 high inflation months
SELECT `year`, month_name, cpi_yoy_pct
FROM inflation_analytics.economic_indicators_final
WHERE cpi_yoy_pct IS NOT NULL
ORDER BY cpi_yoy_pct DESC
LIMIT 5;

-- Top 5 low inflation months
SELECT `year`, month_name, cpi_yoy_pct
FROM inflation_analytics.economic_indicators_final
WHERE cpi_yoy_pct IS NOT NULL
ORDER BY cpi_yoy_pct ASC
LIMIT 5;
SELECT `year`, COUNT(*) AS total_months
FROM inflation_analytics.economic_indicators_final
GROUP BY `year`
ORDER BY `year`;
USE inflation_analytics;
SELECT 
    YEAR(observation_date) AS year,
    ROUND(AVG(YoY_Inflation), 2) AS avg_inflation
FROM economic_indicators
GROUP BY YEAR(observation_date)
ORDER BY year;
SELECT 
    observation_date,
    YoY_Inflation
FROM economic_indicators
ORDER BY YoY_Inflation DESC
LIMIT 1;
SELECT 
    observation_date,
    YoY_Inflation
FROM economic_indicators
WHERE YoY_Inflation IS NOT NULL
ORDER BY YoY_Inflation ASC
LIMIT 1;
SELECT
    observation_date,
    ROUND(MoM_Inflation, 2) AS monthly_inflation
FROM economic_indicators
WHERE MoM_Inflation IS NOT NULL
ORDER BY observation_date;
SELECT
    YEAR(observation_date) AS year,
    ROUND(AVG(FEDFUNDS), 2) AS avg_interest_rate
FROM economic_indicators
GROUP BY YEAR(observation_date)
ORDER BY year;
-- Year-wise Data Count
SELECT `year`, COUNT(*) AS total_months
FROM inflation_analytics.economic_indicators_final
GROUP BY `year`
ORDER BY `year`;
-- 8. Monthly Inflation Trend
SELECT 
    `date`,
    ROUND(cpi_yoy_pct, 2) AS inflation_rate
FROM inflation_analytics.economic_indicators_final
WHERE cpi_yoy_pct IS NOT NULL
ORDER BY `date`;
-- 9. Quarterly Average Inflation
SELECT 
    `year`,
    `quarter`,
    ROUND(AVG(cpi_yoy_pct), 2) AS avg_inflation
FROM inflation_analytics.economic_indicators_final
GROUP BY `year`, `quarter`
ORDER BY `year`, `quarter`;
-- 10. Inflation Category Distribution
SELECT 
    inflation_category,
    COUNT(*) AS total_months
FROM inflation_analytics.economic_indicators_final
WHERE inflation_category IS NOT NULL
GROUP BY inflation_category
ORDER BY total_months DESC;
-- 11. Yearly Highest and Lowest Inflation
SELECT 
    `year`,
    ROUND(MAX(cpi_yoy_pct), 2) AS highest_inflation,
    ROUND(MIN(cpi_yoy_pct), 2) AS lowest_inflation
FROM inflation_analytics.economic_indicators_final
GROUP BY `year`
ORDER BY `year`;
-- 12. Yearly Average Real Interest Rate
SELECT 
    `year`,
    ROUND(AVG(real_interest_rate), 2) AS avg_real_interest_rate
FROM inflation_analytics.economic_indicators_final
GROUP BY `year`
ORDER BY `year`;
-- 13. Yearly Average Oil Price Change
SELECT
    `year`,
    ROUND(AVG(wti_mom_pct), 2) AS avg_oil_price_change
FROM inflation_analytics.economic_indicators_final
GROUP BY `year`
ORDER BY `year`;
-- 14. Yearly Inflation Change
WITH yearly AS (
    SELECT 
        `year`,
        AVG(cpi_yoy_pct) AS avg_inflation
    FROM inflation_analytics.economic_indicators_final
    GROUP BY `year`
)
SELECT
    `year`,
    ROUND(avg_inflation, 2) AS avg_inflation,
    ROUND(avg_inflation - LAG(avg_inflation) OVER (ORDER BY `year`), 2) AS inflation_change
FROM yearly
ORDER BY `year`;
-- 15. Inflation vs Real Interest Rate
SELECT
    `year`,
    ROUND(AVG(cpi_yoy_pct), 2) AS avg_inflation,
    ROUND(AVG(real_interest_rate), 2) AS avg_real_interest_rate
FROM inflation_analytics.economic_indicators_final
GROUP BY `year`
ORDER BY `year`;
SELECT COUNT(*) AS total_rows
FROM inflation_analytics.economic_indicators_final;