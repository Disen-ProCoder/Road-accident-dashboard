import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Load casualties file
cas = pd.read_csv(
    'data/raw/dft-road-casualty-statistics-casualty-last-5-years.csv',
    low_memory=False
)
cas.columns = cas.columns.str.lower().str.strip()
print(f"Casualties shape: {cas.shape}")

acc = pd.read_csv('data/clean/accidents_clean.csv')

join_key = 'collision_index' if 'collision_index' in cas.columns else 'accident_index'
cas = cas.rename(columns={join_key: 'Accident_Index'})

df = cas.merge(acc[['Accident_Index', 'severity_label', 'year', 'area_label', 'Speed_limit']], on='Accident_Index', how='inner')

# ── Casualty class (who gets hurt) ───────────────────────────────────────────
class_map = {1: 'Driver/Rider', 2: 'Passenger', 3: 'Pedestrian'}
if 'casualty_class' in df.columns:
    df['casualty_class_label'] = df['casualty_class'].map(class_map)
    class_sev = df.groupby(['casualty_class_label', 'severity_label']).size().unstack(fill_value=0).reset_index()
    class_sev.to_csv('outputs/casualty_class_severity.csv', index=False)

    if 'Fatal' in class_sev.columns:
        fig, axes = plt.subplots(1, 3, figsize=(12, 4))
        severity_cols = [c for c in ['Fatal', 'Serious', 'Slight'] if c in class_sev.columns]
        colors = {'Fatal': '#dc2626', 'Serious': '#d97706', 'Slight': '#2563eb'}
        for i, sev in enumerate(severity_cols):
            axes[i].pie(
                class_sev[sev],
                labels=class_sev['casualty_class_label'],
                autopct='%1.1f%%',
                colors=['#dc2626', '#d97706', '#2563eb'],
                startangle=90
            )
            axes[i].set_title(f'{sev} casualties')
        plt.suptitle('Who gets hurt — casualty class by severity', fontsize=13)
        plt.tight_layout()
        plt.savefig('outputs/casualty_class_pie.png', dpi=150)
        plt.close()
        print("✅ Saved: outputs/casualty_class_pie.png")

# ── Pedestrian casualties by age ─────────────────────────────────────────────
age_band_map = {
    1: '0-5', 2: '6-10', 3: '11-15', 4: '16-20', 5: '21-25',
    6: '26-35', 7: '36-45', 8: '46-55', 9: '56-65', 10: '66-75', 11: '75+'
}
if 'casualty_class' in df.columns and 'age_band_of_casualty' in df.columns:
    peds = df[df['casualty_class'] == 3].copy()
    peds['age_band_label'] = peds['age_band_of_casualty'].map(age_band_map)
    ped_age = peds.groupby(['age_band_label', 'severity_label']).size().unstack(fill_value=0).reset_index()
    ped_age.to_csv('outputs/pedestrian_age_severity.csv', index=False)

# ── Casualty severity by road area ───────────────────────────────────────────
if 'area_label' in df.columns:
    area_cas = df.groupby(['area_label', 'severity_label']).size().unstack(fill_value=0).reset_index()
    area_cas.to_csv('outputs/casualty_area_severity.csv', index=False)

# ── Year-on-year casualty trend ───────────────────────────────────────────────
yearly = df.groupby(['year', 'severity_label']).size().unstack(fill_value=0).reset_index()
yearly.to_csv('outputs/casualty_yearly_trend.csv', index=False)

if 'Fatal' in yearly.columns:
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(yearly['year'], yearly.get('Fatal', 0), color='#dc2626', marker='o', linewidth=2, label='Fatal')
    ax.plot(yearly['year'], yearly.get('Serious', 0), color='#d97706', marker='o', linewidth=2, label='Serious')
    ax.set_title('Casualties by severity — year-on-year trend')
    ax.set_xlabel('Year')
    ax.set_ylabel('Casualties')
    ax.legend()
    ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('outputs/casualty_trend.png', dpi=150)
    plt.close()
    print("✅ Saved: outputs/casualty_trend.png")

# ── Save enriched casualty data for Power BI ─────────────────────────────────
keep = ['Accident_Index', 'severity_label', 'year', 'area_label', 'Speed_limit']
if 'casualty_class_label' in df.columns: keep.append('casualty_class_label')
if 'age_band_of_casualty' in df.columns:
    df['casualty_age_band'] = df['age_band_of_casualty'].map(age_band_map)
    keep.append('casualty_age_band')
if 'sex_of_casualty' in df.columns:
    df['casualty_sex'] = df['sex_of_casualty'].map({1: 'Male', 2: 'Female'})
    keep.append('casualty_sex')

df[[c for c in keep if c in df.columns]].to_csv('outputs/casualty_enriched.csv', index=False)
print("✅ Saved: outputs/casualty_enriched.csv")
print("✅ Saved: outputs/casualty_yearly_trend.csv")
