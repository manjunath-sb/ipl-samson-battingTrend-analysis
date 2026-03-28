import pandas as pd

# Load data
df = pd.read_csv("data/processed/samson_match_level.csv")

# -----------------------------
# Define phases (same as before)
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
# Distribution metrics
# -----------------------------
distribution = df.groupby("phase_3").agg(
    matches=("match_file", "count"),
    avg_runs=("runs", "mean"),
    median_runs=("runs", "median"),
    low_scores=("runs", lambda x: (x < 20).sum()),
    fifties=("runs", lambda x: (x >= 50).sum())
).reset_index()

# Percentages
distribution["low_score_pct"] = distribution["low_scores"] / distribution["matches"] * 100
distribution["fifty_pct"] = distribution["fifties"] / distribution["matches"] * 100

# Save
distribution.to_csv("data/processed/samson_distribution_analysis.csv", index=False)

print("Distribution Analysis:")
print(distribution)