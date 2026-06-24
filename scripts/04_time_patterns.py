import pandas as pd
import matplotlib
matplotlib.use('Agg')  # non-interactive backend — saves files without opening windows
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/clean/accidents_clean.csv')

day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

# Pivot: rows = hour of day, columns = day of week
pivot = df.pivot_table(
    index='hour',
    columns='day_of_week',
    values='Accident_Index',
    aggfunc='count'
)[day_order]

fig, ax = plt.subplots(figsize=(12, 7))
sns.heatmap(
    pivot, cmap='YlOrRd', ax=ax, linewidths=0.3,
    annot=False, cbar_kws={'label': 'Number of accidents'}
)
ax.set_title('Accident frequency — hour of day vs day of week', fontsize=14)
ax.set_xlabel('Day of week')
ax.set_ylabel('Hour of day (0–23)')
plt.tight_layout()
plt.savefig('outputs/time_heatmap.png', dpi=150)
plt.close()
print("✅ Saved: outputs/time_heatmap.png")

# Bar chart: accidents by hour (fatal only)
fatal = df[df['severity_label'] == 'Fatal']
hourly = fatal.groupby('hour').size().reset_index(name='count')

fig2, ax2 = plt.subplots(figsize=(12, 4))
ax2.bar(hourly['hour'], hourly['count'], color='#dc2626')
ax2.set_title('Fatal accidents by hour of day')
ax2.set_xlabel('Hour')
ax2.set_ylabel('Fatal accidents')
ax2.set_xticks(range(24))
plt.tight_layout()
plt.savefig('outputs/fatal_by_hour.png', dpi=150)
plt.close()
print("✅ Saved: outputs/fatal_by_hour.png")

# Monthly trend
monthly = df.groupby(['year', 'month']).size().reset_index(name='count')
fig3, ax3 = plt.subplots(figsize=(14, 4))
for yr, grp in monthly.groupby('year'):
    ax3.plot(grp['month'], grp['count'], alpha=0.4, linewidth=1)
ax3.set_title('Monthly accidents by year (all years overlaid)')
ax3.set_xlabel('Month')
ax3.set_ylabel('Accidents')
ax3.set_xticks(range(1, 13))
ax3.set_xticklabels(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
plt.tight_layout()
plt.savefig('outputs/monthly_trend.png', dpi=150)
plt.close()
print("✅ Saved: outputs/monthly_trend.png")
