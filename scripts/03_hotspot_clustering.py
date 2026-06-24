import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN

df = pd.read_csv('data/clean/accidents_clean.csv')

# Use only Fatal + Serious accidents for hotspot detection
df_sev = df[df['severity_label'].isin(['Fatal', 'Serious'])].copy()
print(f"Serious/Fatal accidents: {len(df_sev):,}")

# DBSCAN needs coordinates in radians for haversine metric
coords = np.radians(df_sev[['Latitude', 'Longitude']].values)

# eps = 100m in radians (100m / Earth radius 6,371,000m)
# min_samples = 10 means at least 10 serious accidents within 100m = hotspot
db = DBSCAN(
    eps=100 / 6371000,
    min_samples=10,
    algorithm='ball_tree',
    metric='haversine'
).fit(coords)

df_sev['cluster'] = db.labels_

# Cluster -1 = noise (isolated accidents, not hotspots)
hotspots = df_sev[df_sev['cluster'] >= 0]
n_clusters = hotspots['cluster'].nunique()
print(f"Found {n_clusters} hotspot clusters")

# Summarise each hotspot cluster
cluster_summary = hotspots.groupby('cluster').agg(
    accident_count=('Accident_Index', 'count'),
    fatal_count=('severity_label', lambda x: (x == 'Fatal').sum()),
    centre_lat=('Latitude', 'mean'),
    centre_lon=('Longitude', 'mean')
).reset_index()

# Risk score: each accident = 1 point, each fatal = 5 extra points
cluster_summary['risk_score'] = (
    cluster_summary['accident_count'] * 1 +
    cluster_summary['fatal_count'] * 5
)

top_hotspots = cluster_summary.sort_values('risk_score', ascending=False).head(20)
top_hotspots.to_csv('outputs/top_hotspots.csv', index=False)

print("\nTop 10 hotspots:")
print(top_hotspots[['centre_lat', 'centre_lon', 'accident_count', 'fatal_count', 'risk_score']].head(10).to_string())
print("\n✅ Saved: outputs/top_hotspots.csv")
