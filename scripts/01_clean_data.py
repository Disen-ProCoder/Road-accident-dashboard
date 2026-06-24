import pandas as pd
import numpy as np

# Load raw collision data — actual DfT filename
df = pd.read_csv(
    'data/raw/dft-road-casualty-statistics-collision-last-5-years.csv',
    low_memory=False
)

print(f"Raw shape: {df.shape}")
print(df.isnull().sum().sort_values(ascending=False).head(10))

# Drop rows missing coordinates (critical for map)
df = df.dropna(subset=['latitude', 'longitude'])

# Filter valid UK coordinate range
df = df[
    (df['latitude'].between(49.8, 60.9)) &
    (df['longitude'].between(-8.2, 1.8))
]

# Parse datetime — files use DD/MM/YYYY HH:MM format
df['datetime'] = pd.to_datetime(
    df['date'].astype(str) + ' ' + df['time'].astype(str),
    format='%d/%m/%Y %H:%M', errors='coerce'
)
df = df.dropna(subset=['datetime'])

# Extract time features
df['year']         = df['datetime'].dt.year
df['month']        = df['datetime'].dt.month
df['month_name']   = df['datetime'].dt.strftime('%b')
df['day_of_week']  = df['datetime'].dt.day_name()
df['hour']         = df['datetime'].dt.hour
df['is_rush_hour'] = (df['hour'].isin(range(7, 10))) | (df['hour'].isin(range(16, 19)))
df['is_weekend']   = df['datetime'].dt.dayofweek >= 5

# Decode categorical codes to readable labels
# actual column is 'collision_severity' (1=Fatal, 2=Serious, 3=Slight)
severity_map = {1: 'Fatal', 2: 'Serious', 3: 'Slight'}
df['severity_label'] = df['collision_severity'].map(severity_map)

weather_map = {
    1: 'Fine no wind', 2: 'Raining no wind', 3: 'Snowing no wind',
    4: 'Fine + high winds', 5: 'Raining + high winds',
    6: 'Snowing + high winds', 7: 'Fog or mist', 9: 'Unknown'
}
df['weather_label'] = df['weather_conditions'].map(weather_map)

surface_map = {
    1: 'Dry', 2: 'Wet or damp', 3: 'Snow',
    4: 'Frost or ice', 5: 'Flood over 3cm'
}
df['surface_label'] = df['road_surface_conditions'].map(surface_map)

light_map = {
    1: 'Daylight', 4: 'Dark - lights lit',
    5: 'Dark - lights unlit', 6: 'Dark - no lighting',
    7: 'Dark - unknown'
}
df['light_label'] = df['light_conditions'].map(light_map)

area_map = {1: 'Urban', 2: 'Rural'}
df['area_label'] = df['urban_or_rural_area'].map(area_map)

# Select final columns using actual column names from the file
keep_cols = [
    'collision_index', 'latitude', 'longitude',
    'datetime', 'year', 'month', 'month_name',
    'day_of_week', 'hour', 'is_rush_hour', 'is_weekend',
    'severity_label', 'weather_label', 'surface_label',
    'light_label', 'area_label', 'speed_limit',
    'number_of_casualties'
]
keep_cols = [c for c in keep_cols if c in df.columns]
df_clean = df[keep_cols].copy()

# Rename to standard names used by all downstream scripts
df_clean = df_clean.rename(columns={
    'collision_index':     'Accident_Index',
    'latitude':            'Latitude',
    'longitude':           'Longitude',
    'speed_limit':         'Speed_limit',
    'number_of_casualties':'Number_of_Casualties'
})

print(f"\nClean shape: {df_clean.shape}")
print(f"Years covered: {df_clean['year'].min()} – {df_clean['year'].max()}")
print(f"Severity breakdown:\n{df_clean['severity_label'].value_counts()}")

df_clean.to_csv('data/clean/accidents_clean.csv', index=False)
print("\n✅ Saved: data/clean/accidents_clean.csv")
