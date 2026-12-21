from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "daily_punctuality_summary.csv"
)

OUTPUT_DIR = PROJECT_DIR / "visualisations"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "daily_punctuality.png"

# --------------------------------------------------
# 2. LOAD AND PREPARE DATA
# --------------------------------------------------

df = pd.read_csv(INPUT_FILE)

df["service_date"] = pd.to_datetime(df["service_date"])
df = df.sort_values("service_date")

dates = df["service_date"]
arrivals = df["arrival_punctuality_percentage"]
departures = df["departure_punctuality_percentage"]

# --------------------------------------------------
# 3. CALCULATE KPI VALUES
# --------------------------------------------------

# Total non-cancelled events across December
total_arrival_events = df["non_cancelled_arrivals"].sum()
total_departure_events = df["non_cancelled_departures"].sum()

# Total punctual events across December
total_punctual_arrivals = df["punctual_arrivals"].sum()
total_punctual_departures = df["punctual_departures"].sum()

# Calculate weighted overall punctuality
overall_arrival = (
    total_punctual_arrivals / total_arrival_events * 100
)

overall_departure = (
    total_punctual_departures / total_departure_events * 100
)

# Best and worst arrival punctuality days
best_idx = df["arrival_punctuality_percentage"].idxmax()
worst_idx = df["arrival_punctuality_percentage"].idxmin()

best_date = df.loc[best_idx, "service_date"]
worst_date = df.loc[worst_idx, "service_date"]

best_value = df.loc[best_idx, "arrival_punctuality_percentage"]
worst_value = df.loc[worst_idx, "arrival_punctuality_percentage"]

# --------------------------------------------------
# 4. FIGURE AND LAYOUT
# --------------------------------------------------

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
})

fig = plt.figure(figsize=(16, 10))
fig.patch.set_facecolor("#F4F7FB")

# Main chart occupies the lower part
ax = fig.add_axes([0.08, 0.13, 0.88, 0.57])
ax.set_facecolor("white")

# --------------------------------------------------
# 5. KPI SUMMARY CARDS
# --------------------------------------------------

kpis = [
    (
        "ARRIVAL PUNCTUALITY",
        f"{overall_arrival:.2f}%",
        "#1769AA"
    ),
    (
        "DEPARTURE PUNCTUALITY",
        f"{overall_departure:.2f}%",
        "#E87524"
    ),
    (
        "BEST ARRIVAL DAY",
        f"{best_date:%d %b} | {best_value:.2f}%",
        "#16865B"
    ),
]

card_positions = [0.08, 0.38, 0.68]

for (label, value, color), x in zip(kpis, card_positions):

    fig.text(
        x,
        0.86,
        label,
        fontsize=9,
        fontweight="bold",
        color="#64748B"
    )

    fig.text(
        x,
        0.805,
        value,
        fontsize=19,
        fontweight="bold",
        color=color,
        bbox=dict(
            boxstyle="round,pad=0.55",
            facecolor="white",
            edgecolor="#DCE3EC"
        )
    )

# --------------------------------------------------
# 6. CHART TITLE AND SUBTITLE
# --------------------------------------------------

fig.text(
    0.08,
    0.955,
    "DEUTSCHE BAHN | DAILY PUNCTUALITY ANALYSIS",
    fontsize=17,
    fontweight="bold",
    color="#172B4D"
)

fig.text(
    0.08,
    0.925,
    "Arrival vs Departure Performance | December 2025",
    fontsize=11,
    color="#64748B"
)

# --------------------------------------------------
# 7. HIGHLIGHT CHRISTMAS PERIOD
# --------------------------------------------------

ax.axvspan(
    pd.Timestamp("2025-12-24"),
    pd.Timestamp("2025-12-29"),
    color="#F4B942",
    alpha=0.13,
    zorder=0
)

# --------------------------------------------------
# 8. PLOT ARRIVAL AND DEPARTURE LINES
# --------------------------------------------------

ax.plot(
    dates,
    arrivals,
    color="#1769AA",
    linewidth=2.8,
    marker="o",
    markersize=6,
    markeredgecolor="white",
    markeredgewidth=1.2,
    label="Arrival punctuality",
    zorder=3
)

ax.plot(
    dates,
    departures,
    color="#E87524",
    linewidth=2.8,
    marker="s",
    markersize=5.5,
    markeredgecolor="white",
    markeredgewidth=1.2,
    label="Departure punctuality",
    zorder=4
)

# Shade the small difference between the two lines
ax.fill_between(
    dates,
    arrivals,
    departures,
    color="#8A9BAE",
    alpha=0.16,
    zorder=2
)

# --------------------------------------------------
# 9. ANNOTATE BEST AND WORST DAYS
# --------------------------------------------------

ax.annotate(
    f"Best day\n{best_date:%d Dec}: {best_value:.2f}%",
    xy=(best_date, best_value),
    xytext=(-45, -48),
    textcoords="offset points",
    arrowprops=dict(
        arrowstyle="->",
        color="#1769AA"
    ),
    fontsize=9,
    fontweight="bold",
    color="#1769AA",
    bbox=dict(
        boxstyle="round,pad=0.4",
        fc="#E8F2FC",
        ec="#1769AA"
    )
)

ax.annotate(
    f"Worst day\n{worst_date:%d Dec}: {worst_value:.2f}%",
    xy=(worst_date, worst_value),
    xytext=(35, -45),
    textcoords="offset points",
    arrowprops=dict(
        arrowstyle="->",
        color="#C0392B"
    ),
    fontsize=9,
    fontweight="bold",
    color="#C0392B",
    bbox=dict(
        boxstyle="round,pad=0.4",
        fc="#FDEDEC",
        ec="#C0392B"
    )
)

# --------------------------------------------------
# 10. AXIS FORMATTING
# --------------------------------------------------

ax.set_ylim(78, 96)
ax.set_yticks(range(78, 97, 2))

ax.xaxis.set_major_locator(mdates.DayLocator(interval=2))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))

ax.set_xlabel("Service date", fontweight="bold", labelpad=10)
ax.set_ylabel("Punctuality (%)", fontweight="bold", labelpad=10)

# --------------------------------------------------
# 11. GRID AND LEGEND
# --------------------------------------------------

ax.grid(
    True,
    axis="y",
    linestyle="--",
    linewidth=0.8,
    alpha=0.35,
    color="#94A3B8"
)

ax.grid(
    True,
    axis="x",
    linestyle=":",
    linewidth=0.5,
    alpha=0.2
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.spines["left"].set_color("#CBD5E1")
ax.spines["bottom"].set_color("#CBD5E1")

ax.legend(
    loc="upper left",
    frameon=True,
    facecolor="white",
    edgecolor="#DCE3EC",
    fontsize=9
)

# --------------------------------------------------
# 12. EXPLANATORY NOTES
# --------------------------------------------------

fig.text(
    0.08,
    0.075,
    "Punctuality definition: delay < 6 minutes. "
    "Cancelled events are excluded from punctuality calculations.",
    fontsize=9,
    color="#475569"
)

fig.text(
    0.08,
    0.045,
    "Highlighted area: Christmas period (24–28 December 2025).",
    fontsize=9,
    color="#9A6700"
)

fig.text(
    0.98,
    0.015,
    "Source: Deutsche Bahn punctuality dataset | December 2025",
    ha="right",
    fontsize=8,
    color="#64748B"
)

# --------------------------------------------------
# 13. SAVE AND DISPLAY
# --------------------------------------------------

plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()

print(f"\nChart saved successfully at:\n{OUTPUT_FILE}")

print("\nOVERALL KPI SUMMARY")
print(f"Arrival punctuality:   {overall_arrival:.2f}%")
print(f"Departure punctuality: {overall_departure:.2f}%")
print(f"Best arrival day:      {best_date:%d %B %Y}")
print(f"Worst arrival day:     {worst_date:%d %B %Y}")
