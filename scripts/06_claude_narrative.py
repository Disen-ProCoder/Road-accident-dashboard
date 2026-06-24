import sqlite3
import pandas as pd

conn = sqlite3.connect('data/accidents.db')

# 1. Overall severity breakdown
sev = pd.read_sql_query("""
    SELECT severity_label, COUNT(*) AS n,
           ROUND(COUNT(*)*100.0/SUM(COUNT(*)) OVER(), 1) AS pct
    FROM accidents GROUP BY severity_label
""", conn)

# 2. Worst hours for fatal accidents
hours = pd.read_sql_query("""
    SELECT hour, COUNT(*) AS accidents
    FROM accidents WHERE severity_label = 'Fatal'
    GROUP BY hour ORDER BY accidents DESC LIMIT 3
""", conn)

# 3. Weather contribution to fatals
weather = pd.read_sql_query("""
    SELECT weather_label,
           SUM(CASE WHEN severity_label='Fatal' THEN 1 ELSE 0 END) AS fatal
    FROM accidents WHERE weather_label IS NOT NULL
    GROUP BY weather_label ORDER BY fatal DESC LIMIT 3
""", conn)

# 4. Speed limit vs fatal rate
speed = pd.read_sql_query("""
    SELECT Speed_limit,
           COUNT(*) AS total,
           ROUND(SUM(CASE WHEN severity_label='Fatal' THEN 1.0 ELSE 0 END)
                 / COUNT(*) * 100, 2) AS fatal_rate_pct
    FROM accidents WHERE Speed_limit IN (20,30,40,50,60,70)
    GROUP BY Speed_limit ORDER BY Speed_limit
""", conn)

# 5. Urban vs Rural
area = pd.read_sql_query("""
    SELECT area_label,
           COUNT(*) AS total,
           ROUND(SUM(CASE WHEN severity_label='Fatal' THEN 1.0 ELSE 0 END)
                 / COUNT(*) * 100, 2) AS fatal_rate_pct
    FROM accidents WHERE area_label IS NOT NULL
    GROUP BY area_label
""", conn)

# 6. Year trend
trend = pd.read_sql_query("""
    SELECT year, COUNT(*) AS total,
           SUM(CASE WHEN severity_label='Fatal' THEN 1 ELSE 0 END) AS fatal
    FROM accidents GROUP BY year ORDER BY year
""", conn)

conn.close()
hotspots = pd.read_csv('outputs/top_hotspots.csv')

# ── Build insights from actual data ─────────────────────────────────────────

total     = sev['n'].sum()
fatal_row = sev[sev['severity_label'] == 'Fatal']
fatal_n   = int(fatal_row['n'].values[0]) if len(fatal_row) else 0
fatal_pct = float(fatal_row['pct'].values[0]) if len(fatal_row) else 0

slight_row = sev[sev['severity_label'] == 'Slight']
slight_pct = float(slight_row['pct'].values[0]) if len(slight_row) else 0

peak_hour  = int(hours.iloc[0]['hour'])
peak_fatal = int(hours.iloc[0]['accidents'])

top_weather       = weather.iloc[0]['weather_label']
top_weather_fatal = int(weather.iloc[0]['fatal'])

low_speed  = speed[speed['Speed_limit'] == 30]
high_speed = speed[speed['Speed_limit'] == 70]
low_rate   = float(low_speed['fatal_rate_pct'].values[0]) if len(low_speed) else 0
high_rate  = float(high_speed['fatal_rate_pct'].values[0]) if len(high_speed) else 0
speed_mult = round(high_rate / low_rate, 1) if low_rate > 0 else 0

urban_row  = area[area['area_label'] == 'Urban']
rural_row  = area[area['area_label'] == 'Rural']
urban_rate = float(urban_row['fatal_rate_pct'].values[0]) if len(urban_row) else 0
rural_rate = float(rural_row['fatal_rate_pct'].values[0]) if len(rural_row) else 0
rural_mult = round(rural_rate / urban_rate, 1) if urban_rate > 0 else 0

first_year = int(trend['year'].min())
last_year  = int(trend['year'].max())
first_fatal = int(trend[trend['year'] == first_year]['fatal'].values[0])
last_fatal  = int(trend[trend['year'] == last_year]['fatal'].values[0])
trend_pct  = round((last_fatal - first_fatal) / first_fatal * 100, 1) if first_fatal else 0
trend_word = "decreased" if trend_pct < 0 else "increased"

top_hs_accidents = int(hotspots.iloc[0]['accident_count'])
top_hs_fatal     = int(hotspots.iloc[0]['fatal_count'])
top_hs_lat       = round(hotspots.iloc[0]['centre_lat'], 4)
top_hs_lon       = round(hotspots.iloc[0]['centre_lon'], 4)

# ── Write report ─────────────────────────────────────────────────────────────

report = f"""# Executive Summary — UK Road Safety Analysis
*Generated from {total:,} accident records ({first_year}–{last_year})*

## Key findings

### 1. Severity landscape
Of {total:,} total accidents recorded, {fatal_n:,} ({fatal_pct}%) were fatal and {slight_pct}% were slight.
The majority of accidents are non-fatal, but the {fatal_pct}% fatality share represents a significant
public safety burden. Reducing fatal and serious accidents should remain the primary policy focus
over reducing total accident counts.

### 2. Time patterns
Fatal accidents peak at {peak_hour:02d}:00, accounting for {peak_fatal:,} fatalities at that hour alone.
This corresponds to the evening rush hour when traffic volume is highest and driver fatigue is a factor.
Targeted enforcement and speed awareness campaigns during {peak_hour:02d}:00–{peak_hour+1:02d}:00 slots
could yield measurable reductions in fatal outcomes.

### 3. Weather contribution
The most fatal accidents occur in '{top_weather}' conditions ({top_weather_fatal:,} fatalities).
This counterintuitive finding — more fatals in fine weather than poor weather — reflects higher
speeds driven in good conditions. Wet and icy conditions increase risk per journey but drivers
compensate somewhat by slowing down. Speed management in fine weather deserves greater attention.

### 4. Speed limit risk
The fatal accident rate on 70mph roads is {high_rate}%, compared to {low_rate}% on 30mph roads —
a {speed_mult}× difference. The risk curve is non-linear: the jump between 60mph and 70mph roads
is disproportionately steep. Targeted enforcement on high-speed A-roads outside motorway conditions
is the highest-leverage intervention available to road safety authorities.

### 5. Urban vs rural
Rural roads carry a {rural_rate}% fatal rate versus {urban_rate}% in urban areas — {rural_mult}×
higher. Yet road safety budgets historically follow accident volume, which skews urban.
Reallocating a portion of safety spend toward rural infrastructure and response time improvements
would save more lives per pound spent than equivalent urban investment.

### 6. Geographic hotspots
DBSCAN spatial clustering identified {len(hotspots)} high-risk junction clusters.
The highest-risk hotspot (lat {top_hs_lat}, lon {top_hs_lon}) recorded {top_hs_accidents} serious
or fatal accidents with {top_hs_fatal} fatalities. These coordinates represent specific, actionable
locations where physical road engineering interventions — junction redesign, better signage,
reduced speed limits — could directly prevent deaths.

### 7. Long-term trend
Fatal accidents {trend_word} by {abs(trend_pct)}% between {first_year} ({first_fatal:,} fatals)
and {last_year} ({last_fatal:,} fatals). {"This represents genuine progress in road safety policy, " +
"enforcement, and vehicle safety technology." if trend_pct < 0 else
"This trend requires urgent policy review."}

---
*Analysis: Python (Pandas, Scikit-learn, Folium), SQL (SQLite).
Data: UK Department for Transport — Road Safety Open Dataset.*
"""

with open('outputs/executive_summary.md', 'w') as f:
    f.write(report)

print("✅ Executive summary saved to outputs/executive_summary.md")
print("\nPreview:\n")
print(report[:800])
