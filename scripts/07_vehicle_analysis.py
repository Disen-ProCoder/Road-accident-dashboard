import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sqlite3

# Load vehicles file
veh = pd.read_csv(
    'data/raw/dft-road-casualty-statistics-vehicle-last-5-years.csv',
    low_memory=False
)
veh.columns = veh.columns.str.lower().str.strip()
print(f"Vehicles shape: {veh.shape}")

# Load clean accidents to join on
acc = pd.read_csv('data/clean/accidents_clean.csv')

# Rename join key to match
join_key_veh = 'collision_index' if 'collision_index' in veh.columns else 'accident_index'
veh = veh.rename(columns={join_key_veh: 'Accident_Index'})

# Merge to get severity
df = veh.merge(acc[['Accident_Index', 'severity_label', 'year', 'hour']], on='Accident_Index', how='inner')

# ── Vehicle type breakdown ────────────────────────────────────────────────────
vehicle_type_map = {
    1: 'Pedal cycle', 2: 'Motorcycle 50cc', 3: 'Motorcycle 125cc',
    4: 'Motorcycle 500cc', 5: 'Motorcycle 500cc+', 8: 'Taxi',
    9: 'Car', 10: 'Minibus', 11: 'Bus/Coach',
    16: 'Ridden horse', 17: 'Agricultural', 18: 'Tram',
    19: 'Van/Goods <=3.5t', 20: 'Goods 3.5-7.5t', 21: 'Goods 7.5t+',
    22: 'Mobility scooter', 23: 'Electric motorcycle', 90: 'Other',
    97: 'Motorcycle unknown', 98: 'Unknown'
}
if 'vehicle_type' in df.columns:
    df['vehicle_type_label'] = df['vehicle_type'].map(vehicle_type_map).fillna('Other')

    vtype_sev = df.groupby(['vehicle_type_label', 'severity_label']).size().unstack(fill_value=0).reset_index()
    vtype_sev.to_csv('outputs/vehicle_type_severity.csv', index=False)

    # Top 8 vehicle types by fatal involvement
    if 'Fatal' in vtype_sev.columns:
        top_types = vtype_sev.nlargest(8, 'Fatal')
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.barh(top_types['vehicle_type_label'], top_types['Fatal'], color='#dc2626')
        ax.set_title('Fatal accident involvement by vehicle type')
        ax.set_xlabel('Fatal accidents')
        plt.tight_layout()
        plt.savefig('outputs/vehicle_type_fatal.png', dpi=150)
        plt.close()
        print("✅ Saved: outputs/vehicle_type_fatal.png")

# ── Driver age band analysis ──────────────────────────────────────────────────
age_band_map = {
    1: '0-5', 2: '6-10', 3: '11-15', 4: '16-20', 5: '21-25',
    6: '26-35', 7: '36-45', 8: '46-55', 9: '56-65', 10: '66-75', 11: '75+'
}
if 'age_band_of_driver' in df.columns:
    df['age_band_label'] = df['age_band_of_driver'].map(age_band_map)
    age_sev = df.groupby(['age_band_label', 'severity_label']).size().unstack(fill_value=0).reset_index()
    age_sev.to_csv('outputs/driver_age_severity.csv', index=False)

    if 'Fatal' in age_sev.columns:
        age_order = ['16-20','21-25','26-35','36-45','46-55','56-65','66-75','75+']
        age_plot = age_sev[age_sev['age_band_label'].isin(age_order)].set_index('age_band_label').reindex(age_order)
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.bar(age_plot.index, age_plot.get('Fatal', 0), color='#dc2626', label='Fatal')
        ax.bar(age_plot.index, age_plot.get('Serious', 0), bottom=age_plot.get('Fatal', 0), color='#d97706', label='Serious')
        ax.set_title('Fatal & Serious accidents by driver age band')
        ax.set_xlabel('Driver age band')
        ax.set_ylabel('Accidents')
        ax.legend()
        plt.tight_layout()
        plt.savefig('outputs/driver_age_severity.png', dpi=150)
        plt.close()
        print("✅ Saved: outputs/driver_age_severity.png")

# ── Speed limit x vehicle type risk table ────────────────────────────────────
if 'vehicle_type_label' in df.columns and 'Speed_limit' in df.columns:
    speed_vtype = df.groupby(['Speed_limit', 'vehicle_type_label']).agg(
        total=('Accident_Index', 'count'),
        fatal=('severity_label', lambda x: (x == 'Fatal').sum())
    ).reset_index()
    speed_vtype['fatal_rate'] = (speed_vtype['fatal'] / speed_vtype['total'] * 100).round(2)
    speed_vtype.to_csv('outputs/speed_vehicle_risk.csv', index=False)

# ── Save enriched vehicle data for Power BI ───────────────────────────────────
cols_to_keep = ['Accident_Index', 'severity_label', 'year', 'hour']
if 'vehicle_type_label' in df.columns:
    cols_to_keep.append('vehicle_type_label')
if 'age_band_label' in df.columns:
    cols_to_keep.append('age_band_label')
if 'sex_of_driver' in df.columns:
    df['driver_sex'] = df['sex_of_driver'].map({1: 'Male', 2: 'Female'})
    cols_to_keep.append('driver_sex')

df[cols_to_keep].to_csv('outputs/vehicle_enriched.csv', index=False)
print("✅ Saved: outputs/vehicle_enriched.csv")
print("✅ Saved: outputs/vehicle_type_severity.csv")
print("✅ Saved: outputs/driver_age_severity.csv")
