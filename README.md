# Road Accident Hotspot Dashboard

An end-to-end data analytics project analysing **503,410 UK road accident records (2020–2024)** to identify dangerous junctions, time patterns, and risk factors — built with Python, SQL, Folium, and Power BI.

---

## Dashboard Preview

![Time Heatmap](outputs/time_heatmap.png)

![Fatal by Hour](outputs/fatal_by_hour.png)

![Monthly Trend](outputs/monthly_trend.png)

![Casualty Trend](outputs/casualty_trend.png)

![Driver Age Severity](outputs/driver_age_severity.png)

---

## Key Findings

| Finding | Stat |
|---|---|
| Total accidents analysed | 503,410 |
| Fatal accidents | 7,490 (1.5%) |
| Peak fatal hour | 16:00 — 477 fatalities |
| 70mph vs 30mph fatal rate | 3.37% vs 0.88% — **3.8× higher** |
| Rural vs Urban fatal rate | 2.87% vs 0.82% — **3.5× higher** |
| Highest-risk hotspot | 64 serious/fatal accidents at one junction |
| Most dangerous condition | Fine weather — 6,168 fatalities (counterintuitive) |
| Fatal trend 2020–2024 | **+8.0%** — requires urgent policy review |

---

## What Was Built

### Python Analysis Pipeline (9 scripts)

| Script | Purpose | Output |
|---|---|---|
| `01_clean_data.py` | Load, clean, feature-engineer 503K records | `accidents_clean.csv` |
| `02_sql_analysis.py` | Load SQLite, run 4 analytical queries | `severity_by_year.csv`, `peak_hours.csv` |
| `03_hotspot_clustering.py` | DBSCAN spatial clustering at 100m radius | `top_hotspots.csv` |
| `04_time_patterns.py` | Hour×day heatmap, monthly trends | 3 PNG charts |
| `05_folium_heatmap.py` | Interactive heatmap with hotspot markers | `accident_heatmap.html` |
| `05b_layered_map.py` | Toggle Fatal/Serious/Slight map layers | `severity_map.html` |
| `07_vehicle_analysis.py` | Vehicle type and driver age breakdown | charts + CSVs |
| `08_casualty_analysis.py` | Who gets hurt — drivers, passengers, pedestrians | charts + CSVs |
| `09_risk_index.py` | Risk scoring, YoY trends, weather×surface matrix | 6 CSVs |

### SQL Queries (4 files)
- `severity_by_year.sql` — accident and casualty counts by year and severity
- `peak_hour_analysis.sql` — fatal rate by hour of day
- `weather_cross_tab.sql` — weather condition × severity cross-tabulation
- `speed_limit_fatality.sql` — fatal rate by speed limit (20–70mph)

### Power BI Dashboard (5 pages)
- **Page 1 — Executive Overview:** 6 KPI cards, YoY trend, severity split
- **Page 2 — Hotspot Map:** Interactive map with severity colour-coding
- **Page 3 — Time Patterns:** Hour×day risk matrix, monthly trend, rush hour analysis
- **Page 4 — Risk Factors:** Speed limit, weather, road surface, lighting deep dive
- **Page 5 — People:** Driver age, vehicle type, casualty class, pedestrian analysis

---

## Tech Stack

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-3.0-green?logo=pandas)
![scikit-learn](https://img.shields.io/badge/scikit--learn-DBSCAN-orange?logo=scikit-learn)
![Folium](https://img.shields.io/badge/Folium-Maps-brightgreen)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![SQLite](https://img.shields.io/badge/SQL-SQLite-lightblue?logo=sqlite)

| Category | Tools |
|---|---|
| Data manipulation | Pandas, NumPy |
| Geospatial | Geopandas, Folium, Shapely |
| Machine learning | Scikit-learn (DBSCAN clustering) |
| Visualisation | Matplotlib, Seaborn, Plotly, Power BI |
| Database | SQLite, SQLAlchemy |
| Environment | Python 3.14, Jupyter Lab |

---

## Project Structure

```
road-accident-dashboard/
├── data/
│   ├── raw/               ← DfT CSV files (not committed — see below)
│   └── clean/             ← accidents_clean.csv (not committed — regenerate)
├── scripts/               ← 9 Python analysis scripts
├── sql/                   ← 4 SQL query files
├── outputs/               ← Charts, CSVs, executive summary
├── powerbi/               ← Power BI .pbix file
├── notebooks/             ← Jupyter notebooks
├── requirements.txt
├── .env.example
└── README.md
```

---

## How to Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/road-accident-dashboard.git
cd road-accident-dashboard
```

### 2. Set up environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

### 3. Download the dataset
Go to [gov.uk/government/statistics/road-safety-data](https://www.gov.uk/government/statistics/road-safety-data) and download:
- `dft-road-casualty-statistics-collision-last-5-years.csv` → save as `data/raw/collision.csv`
- `dft-road-casualty-statistics-vehicle-last-5-years.csv` → save as `data/raw/vehicles.csv`
- `dft-road-casualty-statistics-casualty-last-5-years.csv` → save as `data/raw/casualties.csv`

### 4. Run the pipeline
```bash
python scripts/01_clean_data.py
python scripts/02_sql_analysis.py
python scripts/03_hotspot_clustering.py
python scripts/04_time_patterns.py
python scripts/05_folium_heatmap.py
python scripts/05b_layered_map.py
python scripts/07_vehicle_analysis.py
python scripts/08_casualty_analysis.py
python scripts/09_risk_index.py
```

### 5. View outputs
- Open `outputs/accident_heatmap.html` in Chrome — interactive heatmap
- Open `outputs/severity_map.html` in Chrome — toggle severity layers
- Open `road-accident-pwbi-dash.pbix` in Power BI Desktop

---

## Data Source

**UK Road Safety Data — Department for Transport**
- Publisher: [data.gov.uk](https://www.gov.uk/government/statistics/road-safety-data)
- Licence: [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)
- Coverage: 2020–2024 (last 5 years), ~503K collision records
- Tables: Collisions, Vehicles, Casualties

> Raw data files are not committed to this repo due to size (~250MB). Download links above.

---

## Skills Demonstrated

- **Geospatial analysis** — DBSCAN clustering with haversine metric to identify real junction hotspots by GPS coordinate
- **SQL analytics** — window functions, cross-tabulations, fatal rate calculations
- **Feature engineering** — datetime parsing, rush hour flags, severity weighting, risk scoring
- **Data visualisation** — interactive Folium maps, Matplotlib/Seaborn charts, Power BI dashboard
- **Power BI** — DAX measures, map visuals, drillthrough, conditional formatting, slicers
- **End-to-end pipeline** — raw government CSV → cleaned data → SQL → clustering → maps → dashboard

---

*Data: UK Department for Transport — Road Safety Open Dataset (Open Government Licence)*
