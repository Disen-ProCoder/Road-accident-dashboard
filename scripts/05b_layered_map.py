import folium
import pandas as pd

df = pd.read_csv('data/clean/accidents_clean.csv')

m = folium.Map(location=[52.5, -1.5], zoom_start=7, tiles='CartoDB positron')

colors = {'Fatal': '#dc2626', 'Serious': '#d97706', 'Slight': '#2563eb'}

for severity, color in colors.items():
    layer = folium.FeatureGroup(name=f"{severity} accidents")

    # Fix: define sub first, then sample from sub
    sub = df[df['severity_label'] == severity]
    subset = sub.sample(min(5000, len(sub)), random_state=42)

    for _, row in subset.iterrows():
        folium.CircleMarker(
            [row['Latitude'], row['Longitude']],
            radius=3, color=color, fill=True,
            fill_opacity=0.6, weight=0,
            popup=f"{severity} | {row['weather_label']} | {row['hour']}:00"
        ).add_to(layer)

    layer.add_to(m)

folium.LayerControl().add_to(m)
m.save('outputs/severity_map.html')
print("✅ Saved: outputs/severity_map.html")
print("   Use the layer toggle (top right) to switch between severity levels")
