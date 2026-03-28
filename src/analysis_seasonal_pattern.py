import pandas as pd

# Load data
df = pd.read_csv("data/processed/samson_match_level.csv")

# -----------------------------
# Define phases
# -----------------------------
def get_phase(match_num):
    if match_num <= 2:
        return "Early Peak (1-2)"
    elif match_num <= 6:
        return "Transition (3-6)"
    else:
        return "Stable (7+)"


df["phase_3"] = df["match_number"].apply(get_phase)

# -----------------------------
# Season-wise aggregation
# -----------------------------
season_phase = df.groupby(["season", "phase_3"]).agg(
    matches=("match_file", "count"),
    total_runs=("runs", "sum"),
    total_balls=("balls", "sum"),
    dismissals=("dismissed", "sum")
).reset_index()

# Metrics
season_phase["average"] = season_phase["total_runs"] / season_phase["dismissals"]
season_phase["strike_rate"] = (season_phase["total_runs"] / season_phase["total_balls"]) * 100
season_phase["runs_per_match"] = season_phase["total_runs"] / season_phase["matches"]

# Save
season_phase.to_csv("data/processed/samson_season_phase_detailed.csv", index=False)

print("Season-phase dataset created")
print(season_phase.head(15))