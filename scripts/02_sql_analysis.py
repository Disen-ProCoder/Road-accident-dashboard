import sqlite3
import pandas as pd

conn = sqlite3.connect('data/accidents.db')
df   = pd.read_csv('data/clean/accidents_clean.csv')
df.to_sql('accidents', conn, if_exists='replace', index=False)
print(f"✅ Loaded {len(df):,} rows into SQLite")

# Query 1: Accidents by severity and year
q1 = pd.read_sql_query("""
    SELECT year, severity_label,
           COUNT(*) AS accidents,
           SUM(Number_of_Casualties) AS casualties
    FROM accidents
    GROUP BY year, severity_label
    ORDER BY year
""", conn)
print("\n--- Severity by Year ---")
print(q1.to_string())
q1.to_csv('outputs/severity_by_year.csv', index=False)

# Query 2: Peak hours - when do accidents happen?
q2 = pd.read_sql_query("""
    SELECT hour, severity_label, COUNT(*) AS n
    FROM accidents
    GROUP BY hour, severity_label
    ORDER BY hour
""", conn)
print("\n--- Peak Hours ---")
print(q2.to_string())
q2.to_csv('outputs/peak_hours.csv', index=False)

# Query 3: Weather x severity cross-tab
q3 = pd.read_sql_query("""
    SELECT weather_label, severity_label,
           COUNT(*) AS n,
           ROUND(COUNT(*) * 100.0 /
               SUM(COUNT(*)) OVER (PARTITION BY weather_label), 1) AS pct
    FROM accidents
    WHERE weather_label IS NOT NULL
    GROUP BY weather_label, severity_label
""", conn)
print("\n--- Weather x Severity ---")
print(q3.to_string())
q3.to_csv('outputs/weather_severity.csv', index=False)

# Query 4: Fatal rate by speed limit
q4 = pd.read_sql_query("""
    SELECT Speed_limit,
           COUNT(*) AS total,
           SUM(CASE WHEN severity_label='Fatal' THEN 1 ELSE 0 END) AS fatal,
           ROUND(SUM(CASE WHEN severity_label='Fatal' THEN 1.0 ELSE 0 END)
                 / COUNT(*) * 100, 2) AS fatal_rate_pct
    FROM accidents
    WHERE Speed_limit IN (20,30,40,50,60,70)
    GROUP BY Speed_limit
    ORDER BY Speed_limit
""", conn)
print("\n--- Fatal Rate by Speed Limit ---")
print(q4.to_string())
q4.to_csv('outputs/speed_fatal_rate.csv', index=False)

conn.close()
print("\n✅ All SQL queries saved to outputs/")
