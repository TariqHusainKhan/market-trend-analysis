# Market Intelligence & Trend Analysis Engine

> **Python · Pandas · Statistics · Google Trends API**  
> Time-series demand analysis for digital fitness products across 20+ global markets.

---

## Overview

Built for a fitness studio client exploring global and national interest in workout trends. This engine analyses Google Trends data to answer four strategic business questions — identifying COVID-era demand spikes, keyword shifts, and optimal geographic markets for product expansion.

---

## Business Questions Answered

| # | Question | Answer |
|---|----------|--------|
| 1 | When was global 'workout' search at its peak? | **2020** (April — first COVID lockdown) |
| 2 | Most popular keyword during COVID? | **home workout** |
| 2 | Most popular keyword now? | **gym workout** |
| 3 | Highest interest country (US / Australia / Japan)? | **United States** |
| 4 | Best home workout expansion market (Philippines / Malaysia)? | **Philippines** |

---

## Analysis Pipeline

```
data/workout.csv          → Q1: Global peak year detection
data/three_keywords.csv   → Q2: COVID vs current keyword comparison
data/workout_geo.csv      → Q3 & Q4: Geo-level market analysis
        ↓
analysis.py
  ├── Time-series peak detection (idxmax on worldwide interest)
  ├── Keyword trend comparison across 3 categories
  ├── Geographic interest ranking (20+ countries)
  ├── Seasonal decomposition (trend / seasonality / residual)
  └── 4 visualisations saved to outputs/
```

---

## Key Findings

**COVID permanently shifted the fitness baseline.** 'Home workout' interest spiked 3× during lockdowns (Mar–Jun 2020) and never fully returned to pre-pandemic levels — indicating a structural behaviour change, not just a temporary spike.

**Seasonal pattern:** January peaks every year (New Year resolutions), with a secondary mini-peak in October. This gives a clear campaign window for fitness product launches.

**Geographic insight:** The Philippines outperforms Malaysia in home workout search interest, making it the stronger market for a Southeast Asia virtual product launch.

---

## Visualisations

| Chart | Description |
|-------|-------------|
| `global_workout_trend.png` | Worldwide 'workout' interest over time with COVID window highlighted |
| `keyword_comparison.png` | gym workout vs home workout vs calisthenics (2018–2023) |
| `geo_comparison.png` | Bar chart of interest by country |
| `seasonal_decomposition.png` | Trend / seasonality / residual breakdown |

---

## Project Structure

```
├── analysis.py          # Full analysis + visualisations
├── results.txt          # Findings and strategic recommendations
├── requirements.txt     # Dependencies
├── data/
│   ├── workout.csv          # Global monthly search index for 'workout'
│   ├── three_keywords.csv   # gym workout / home workout / calisthenics
│   └── workout_geo.csv      # Country-level interest scores
└── outputs/             # Generated plots
```

---

## Setup & Run

```bash
git clone https://github.com/<your-username>/market-intelligence-trend-engine.git
cd market-intelligence-trend-engine
pip install -r requirements.txt
python analysis.py
```

---

## Skills Demonstrated

- Time-series analysis with Pandas (peak detection, date slicing)
- Seasonal decomposition using `statsmodels` to isolate trend vs. noise
- Geographic demand segmentation across 20+ markets
- Data-driven strategic recommendations for product growth
- Data visualisation with Matplotlib (4 publication-ready charts)
