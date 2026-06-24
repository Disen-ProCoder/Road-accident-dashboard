SELECT
    hour,
    COUNT(*) AS total_accidents,
    SUM(CASE WHEN severity_label = 'Fatal'   THEN 1 ELSE 0 END) AS fatal,
    SUM(CASE WHEN severity_label = 'Serious' THEN 1 ELSE 0 END) AS serious,
    SUM(CASE WHEN severity_label = 'Slight'  THEN 1 ELSE 0 END) AS slight,
    ROUND(SUM(CASE WHEN severity_label = 'Fatal' THEN 1.0 ELSE 0 END)
          / COUNT(*) * 100, 2) AS fatal_rate_pct
FROM accidents
GROUP BY hour
ORDER BY hour;
