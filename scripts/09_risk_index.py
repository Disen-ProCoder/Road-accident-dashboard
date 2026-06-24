import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('data/clean/accidents_clean.csv')

# ── 1. Risk index by hour x day (for Power BI matrix) ────────────────────────
# Weight: Fatal=10, Serious=3, Slight=1
weight_map = {'Fatal': 10, 'Serious': 3, 'Slight': 1}
df['risk_weight'] = df['severity_label'].map(weight_map).fillna(1)

hour_day = df.groupby(['hour', 'day_of_week']).agg(
    accident_count=('Accident_Index', 'count'),
    risk_score=('risk_weight', 'sum'),
    fatal_count=('severity_label', lambda x: (x == 'Fatal').sum())
).reset_index()
hour_day.to_csv('outputs/risk_hour_day.csv', index=False)
print("✅ Saved: outputs/risk_hour_day.csv")

# ── 2. Monthly risk trend with 3-month rolling average ───────────────────────
monthly = df.groupby(['year', 'month', 'month_name']).agg(
    accidents=('Accident_Index', 'count'),
    fatals=('severity_label', lambda x: (x == 'Fatal').sum()),
    risk_score=('risk_weight', 'sum')
).reset_index()
monthly = monthly.sort_values(['year', 'month'])
monthly['rolling_avg'] = monthly['accidents'].rolling(3, min_periods=1).mean().round(0)
monthly.to_csv('outputs/monthly_risk_trend.csv', index=False)
print("✅ Saved: outputs/monthly_risk_trend.csv")

# ── 3. Weather x Surface combined risk matrix ─────────────────────────────────
weather_surface = df.groupby(['weather_label', 'surface_label']).agg(
    accidents=('Accident_Index', 'count'),
    fatals=('severity_label', lambda x: (x == 'Fatal').sum()),
    fatal_rate=('severity_label', lambda x: round((x == 'Fatal').sum() / len(x) * 100, 2))
).reset_index().dropna()
weather_surface.to_csv('outputs/weather_surface_matrix.csv', index=False)
print("✅ Saved: outputs/weather_surface_matrix.csv")

# ── 4. Speed limit x Light condition risk ────────────────────────────────────
speed_light = df.groupby(['Speed_limit', 'light_label']).agg(
    accidents=('Accident_Index', 'count'),
    fatals=('severity_label', lambda x: (x == 'Fatal').sum()),
    fatal_rate=('severity_label', lambda x: round((x == 'Fatal').sum() / len(x) * 100, 2))
).reset_index().dropna()
speed_light = speed_light[speed_light['Speed_limit'].isin([20, 30, 40, 50, 60, 70])]
speed_light.to_csv('outputs/speed_light_risk.csv', index=False)
print("✅ Saved: outputs/speed_light_risk.csv")

# ── 5. Urban vs Rural deep comparison ────────────────────────────────────────
area_compare = df.groupby(['area_label', 'severity_label', 'year']).size().reset_index(name='count')
area_compare.to_csv('outputs/area_severity_year.csv', index=False)
print("✅ Saved: outputs/area_severity_year.csv")

# ── 6. YoY change table (for KPI card in Power BI) ───────────────────────────
yoy = df.groupby('year').agg(
    total=('Accident_Index', 'count'),
    fatal=('severity_label', lambda x: (x == 'Fatal').sum()),
    serious=('severity_label', lambda x: (x == 'Serious').sum()),
    slight=('severity_label', lambda x: (x == 'Slight').sum()),
    casualties=('Number_of_Casualties', 'sum')
).reset_index()
yoy['fatal_rate_pct'] = (yoy['fatal'] / yoy['total'] * 100).round(2)
yoy['yoy_total_chg'] = yoy['total'].pct_change().mul(100).round(1)
yoy['yoy_fatal_chg'] = yoy['fatal'].pct_change().mul(100).round(1)
yoy.to_csv('outputs/yoy_summary.csv', index=False)
print("✅ Saved: outputs/yoy_summary.csv")

# ── 7. Road type risk chart ───────────────────────────────────────────────────
rush = df.groupby(['is_rush_hour', 'severity_label']).size().unstack(fill_value=0).reset_index()
rush['period'] = rush['is_rush_hour'].map({True: 'Rush hour', False: 'Off-peak'})
rush.to_csv('outputs/rush_hour_severity.csv', index=False)

# Chart: fatal rate rush vs off-peak
if 'Fatal' in rush.columns:
    totals = rush[['Fatal', 'Serious', 'Slight']].sum(axis=1)
    rush['fatal_rate'] = (rush['Fatal'] / totals * 100).round(2)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(rush['period'], rush['fatal_rate'], color=['#dc2626', '#64748b'])
    ax.set_title('Fatal rate: Rush hour vs Off-peak')
    ax.set_ylabel('Fatal rate (%)')
    for i, v in enumerate(rush['fatal_rate']):
        ax.text(i, v + 0.02, f'{v}%', ha='center', fontweight='bold')
    plt.tight_layout()
    plt.savefig('outputs/rush_hour_fatal_rate.png', dpi=150)
    plt.close()
    print("✅ Saved: outputs/rush_hour_fatal_rate.png")

print("\n✅ All risk index outputs saved to outputs/")
