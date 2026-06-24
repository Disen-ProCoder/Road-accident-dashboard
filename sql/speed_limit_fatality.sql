SELECT
    Speed_limit,
    COUNT(*) AS total_accidents,
    SUM(CASE WHEN severity_label = 'Fatal' THEN 1 ELSE 0 END) AS fatal_accidents,
    ROUND(SUM(CASE WHEN severity_label = 'Fatal' THEN 1.0 ELSE 0 END)
          / COUNT(*) * 100, 2) AS fatal_rate_pct,
    ROUND(AVG(Number_of_Casualties), 2) AS avg_casualties
FROM accidents
WHERE Speed_limit IN (20, 30, 40, 50, 60, 70)
GROUP BY Speed_limit
ORDER BY Speed_limit;
