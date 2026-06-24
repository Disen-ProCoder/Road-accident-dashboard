import folium
from folium.plugins import HeatMap
import pandas as pd

df = pd.read_csv('data/clean/accidents_clean.csv')

# Sample 200k points for performance
df_sample = df.sample(min(200_000, len(df)), random_state=42)

# Base map centred on UK
m = folium.Map(location=[52.5, -1.5], zoom_start=6, tiles='CartoDB dark_matter')

# Weight serious/fatal accidents more heavily on the heatmap
weight_map = {'Slight': 0.3, 'Serious': 0.7, 'Fatal': 1.0}
weight_series = df_sample['severity_label'].map(weight_map).fillna(0.3)

# Fast vectorised approach (avoids slow iterrows on 200k rows)
heat_data = df_sample[['Latitude', 'Longitude']].assign(w=weight_series).values.tolist()

HeatMap(
    heat_data, radius=8, blur=10, max_zoom=13,
    gradient={'0.2': 'blue', '0.5': 'orange', '1.0': 'red'}
).add_to(m)

# Add top-20 hotspot markers from clustering step
hotspots = pd.read_csv('outputs/top_hotspots.csv')
for _, row in hotspots.iterrows():
    folium.CircleMarker(
        location=[row['centre_lat'], row['centre_lon']],
        radius=min(20, row['risk_score'] / 50),
        color='#ff0000', fill=True, fill_opacity=0.7,
        popup=folium.Popup(
            f"<b>Hotspot #{int(row['cluster'])}</b><br>"
            f"Accidents: {int(row['accident_count'])}<br>"
            f"Fatal: {int(row['fatal_count'])}<br>"
            f"Risk score: {int(row['risk_score'])}",
            max_width=200
        )
    ).add_to(m)

m.save('outputs/accident_heatmap.html')
print("✅ Map saved: outputs/accident_heatmap.html")
print("   Open this file in Chrome to view the interactive map")
