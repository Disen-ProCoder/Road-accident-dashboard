SELECT
    weather_label,
    severity_label,
    COUNT(*) AS n,
    ROUND(COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER (PARTITION BY weather_label), 1) AS pct_within_weather
FROM accidents
WHERE weather_label IS NOT NULL
GROUP BY weather_label, severity_label
ORDER BY weather_label, severity_label;
