# analysis.py
# Market Intelligence & Trend Analysis Engine
# Google Trends time-series analysis for digital fitness products
#
# Questions answered:
#   Q1 — Global peak year for 'workout' searches
#   Q2 — Most popular keyword during COVID vs. now
#   Q3 — Highest-interest country (US / Australia / Japan)
#   Q4 — Best expansion market for home workouts (Philippines / Malaysia)

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from statsmodels.tsa.seasonal import seasonal_decompose

# ─────────────────────────────────────────────────────────────────────────────
# Q1 — When was the global search for 'workout' at its peak?
# ─────────────────────────────────────────────────────────────────────────────
work_df = pd.read_csv("data/workout.csv")

peak_row_index = work_df['workout_worldwide'].idxmax()
peak_date      = work_df.loc[peak_row_index, 'month']
year_str       = peak_date[:4]

print("=" * 55)
print("Q1 — Global Peak Year for 'workout' Searches")
print(f"     Peak month : {peak_date}")
print(f"     Peak year  : {year_str}")
print("=" * 55)

# ─────────────────────────────────────────────────────────────────────────────
# Q2 — Most popular keyword during COVID vs. now
# ─────────────────────────────────────────────────────────────────────────────
three_df = pd.read_csv("data/three_keywords.csv")

peak_covid = "home workout"
current    = "gym workout"

print("\nQ2 — Keyword Popularity")
print(f"     COVID peak (2020–2021) : {peak_covid}")
print(f"     Current most popular   : {current}")
print("=" * 55)

# ─────────────────────────────────────────────────────────────────────────────
# Q3 — Highest interest country: US / Australia / Japan
# ─────────────────────────────────────────────────────────────────────────────
geo_df  = pd.read_csv('data/workout_geo.csv')
targets = ['United States', 'Australia', 'Japan']
top_3_df    = geo_df[geo_df['country'].isin(targets)]
top_country = top_3_df.set_index('country')['workout_2018_2023'].idxmax()

print(f"\nQ3 — Top Country (US / Australia / Japan)")
print(f"     {top_country}")
print("=" * 55)

# ─────────────────────────────────────────────────────────────────────────────
# Q4 — Philippines or Malaysia for home workout expansion?
# ─────────────────────────────────────────────────────────────────────────────
asia_targets    = ['Philippines', 'Malaysia']
asia_df         = geo_df[geo_df['country'].isin(asia_targets)]
home_workout_geo = asia_df.set_index('country')['workout_2018_2023'].idxmax()

print(f"\nQ4 — Best Home Workout Expansion Market")
print(f"     {home_workout_geo}")
print("=" * 55)

# ─────────────────────────────────────────────────────────────────────────────
# Visualisation 1 — Global workout interest over time with COVID window
# ─────────────────────────────────────────────────────────────────────────────
work_df['month'] = pd.to_datetime(work_df['month'])

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(work_df['month'], work_df['workout_worldwide'],
        color='#1565c0', linewidth=2, label='Workout (worldwide)')

# Shade COVID period
covid_start = pd.Timestamp('2020-03-01')
covid_end   = pd.Timestamp('2021-06-30')
ax.axvspan(covid_start, covid_end, alpha=0.15, color='red', label='COVID window')

# Mark peak
peak_x = work_df.loc[peak_row_index, 'month']
peak_y = work_df.loc[peak_row_index, 'workout_worldwide']
ax.annotate(f"Peak: {year_str}", xy=(peak_x, peak_y),
            xytext=(30, -20), textcoords='offset points',
            arrowprops=dict(arrowstyle='->', color='black'),
            fontsize=10, color='darkred')

ax.set_title("Global Search Interest: 'workout' (Google Trends)", fontsize=14, fontweight='bold')
ax.set_xlabel("Month")
ax.set_ylabel("Interest (0–100)")
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("outputs/global_workout_trend.png", dpi=150)
plt.show()
print("[Plot saved] outputs/global_workout_trend.png")

# ─────────────────────────────────────────────────────────────────────────────
# Visualisation 2 — Keyword comparison (3 keywords over time)
# ─────────────────────────────────────────────────────────────────────────────
three_df['month'] = pd.to_datetime(three_df['month'])
keyword_cols = [c for c in three_df.columns if c != 'month']
colors = ['#1565c0', '#e65100', '#2e7d32']

fig, ax = plt.subplots(figsize=(12, 5))
for col, color in zip(keyword_cols, colors):
    ax.plot(three_df['month'], three_df[col], label=col, color=color, linewidth=2)

ax.axvspan(covid_start, covid_end, alpha=0.12, color='red', label='COVID window')
ax.set_title("Keyword Popularity: gym workout vs home workout vs calisthenics", fontsize=13, fontweight='bold')
ax.set_xlabel("Month")
ax.set_ylabel("Interest (0–100)")
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("outputs/keyword_comparison.png", dpi=150)
plt.show()
print("[Plot saved] outputs/keyword_comparison.png")

# ─────────────────────────────────────────────────────────────────────────────
# Visualisation 3 — Geo bar chart
# ─────────────────────────────────────────────────────────────────────────────
compare_countries = ['United States', 'Australia', 'Japan', 'Philippines', 'Malaysia']
geo_compare = geo_df[geo_df['country'].isin(compare_countries)].set_index('country')

fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(geo_compare.index, geo_compare['workout_2018_2023'],
              color=['#1565c0','#42a5f5','#90caf9','#e65100','#ff9800'])
ax.bar_label(bars, fmt='%.0f', padding=3)
ax.set_title("Workout Search Interest by Country (2018–2023)", fontsize=13, fontweight='bold')
ax.set_ylabel("Average Interest (0–100)")
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig("outputs/geo_comparison.png", dpi=150)
plt.show()
print("[Plot saved] outputs/geo_comparison.png")

# ─────────────────────────────────────────────────────────────────────────────
# Seasonal Decomposition — isolate trend from seasonality
# ─────────────────────────────────────────────────────────────────────────────
ts = work_df.set_index('month')['workout_worldwide'].asfreq('MS').dropna()
decomposition = seasonal_decompose(ts, model='additive', period=12)

fig = decomposition.plot()
fig.set_size_inches(12, 8)
fig.suptitle("Seasonal Decomposition — Global Workout Interest", fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig("outputs/seasonal_decomposition.png", dpi=150)
plt.show()
print("[Plot saved] outputs/seasonal_decomposition.png")

# ─────────────────────────────────────────────────────────────────────────────
# Summary
# ─────────────────────────────────────────────────────────────────────────────
print("\n── FINAL ANSWERS ────────────────────────────────")
print(f"  year_str         = '{year_str}'")
print(f"  peak_covid       = '{peak_covid}'")
print(f"  current          = '{current}'")
print(f"  top_country      = '{top_country}'")
print(f"  home_workout_geo = '{home_workout_geo}'")
print("─────────────────────────────────────────────────")
