import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/samson_match_level.csv")

# -----------------------------
# Phase summary (final answer)
# -----------------------------
summary = df.groupby("phase").agg(
    matches=("match_file", "count"),
    total_runs=("runs", "sum"),
    total_balls=("balls", "sum"),
    dismissals=("dismissed", "sum"),
    fifties=("runs", lambda x: ((x >= 50) & (x < 100)).sum()),
    hundreds=("runs", lambda x: (x >= 100).sum())
).reset_index()

# Derived metrics
summary["average"] = summary["total_runs"] / summary["dismissals"]
summary["strike_rate"] = (summary["total_runs"] / summary["total_balls"]) * 100

# Save
summary.to_csv("data/processed/samson_phase_summary.csv", index=False)

print("Phase Summary:")
print(summary)


# -----------------------------
# Optional: Season-wise split
# -----------------------------
season_summary = df.groupby(["season", "phase"]).agg(
    matches=("match_file", "count"),
    runs=("runs", "sum")
).reset_index()

season_summary.to_csv("data/processed/samson_season_phase.csv", index=False)

print("\nSeason-wise data saved")