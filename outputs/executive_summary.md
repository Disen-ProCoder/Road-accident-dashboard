# Executive Summary — UK Road Safety Analysis
*Generated from 503,410 accident records (2020–2024)*

## Key findings

### 1. Severity landscape
Of 503,410 total accidents recorded, 7,490 (1.5%) were fatal and 76.7% were slight.
The majority of accidents are non-fatal, but the 1.5% fatality share represents a significant
public safety burden. Reducing fatal and serious accidents should remain the primary policy focus
over reducing total accident counts.

### 2. Time patterns
Fatal accidents peak at 16:00, accounting for 477 fatalities at that hour alone.
This corresponds to the evening rush hour when traffic volume is highest and driver fatigue is a factor.
Targeted enforcement and speed awareness campaigns during 16:00–17:00 slots
could yield measurable reductions in fatal outcomes.

### 3. Weather contribution
The most fatal accidents occur in 'Fine no wind' conditions (6,168 fatalities).
This counterintuitive finding — more fatals in fine weather than poor weather — reflects higher
speeds driven in good conditions. Wet and icy conditions increase risk per journey but drivers
compensate somewhat by slowing down. Speed management in fine weather deserves greater attention.

### 4. Speed limit risk
The fatal accident rate on 70mph roads is 3.37%, compared to 0.88% on 30mph roads —
a 3.8× difference. The risk curve is non-linear: the jump between 60mph and 70mph roads
is disproportionately steep. Targeted enforcement on high-speed A-roads outside motorway conditions
is the highest-leverage intervention available to road safety authorities.

### 5. Urban vs rural
Rural roads carry a 2.87% fatal rate versus 0.82% in urban areas — 3.5×
higher. Yet road safety budgets historically follow accident volume, which skews urban.
Reallocating a portion of safety spend toward rural infrastructure and response time improvements
would save more lives per pound spent than equivalent urban investment.

### 6. Geographic hotspots
DBSCAN spatial clustering identified 20 high-risk junction clusters.
The highest-risk hotspot (lat 51.4617, lon -0.1157) recorded 64 serious
or fatal accidents with 5 fatalities. These coordinates represent specific, actionable
locations where physical road engineering interventions — junction redesign, better signage,
reduced speed limits — could directly prevent deaths.

### 7. Long-term trend
Fatal accidents increased by 8.0% between 2020 (1,391 fatals)
and 2024 (1,502 fatals). This trend requires urgent policy review.

---
*Analysis: Python (Pandas, Scikit-learn, Folium), SQL (SQLite).
Data: UK Department for Transport — Road Safety Open Dataset.*
