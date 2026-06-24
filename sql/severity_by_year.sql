SELECT
    year,
    severity_label,
    COUNT(*) AS accidents,
    SUM(Number_of_Casualties) AS casualties,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY year), 1) AS pct_of_year
FROM accidents
GROUP BY year, severity_label
ORDER BY year, severity_label;
