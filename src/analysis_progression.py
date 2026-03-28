import pandas as pd

# Load data
df = pd.read_csv("data/processed/samson_match_level.csv")

# -----------------------------
# Aggregate by match_number
# -----------------------------
progression = df.groupby("match_number").agg(
    matches=("match_file", "count"),
    total_runs=("runs", "sum"),
    total_balls=("balls", "sum"),
    dismissals=("dismissed", "sum")
).reset_index()

# Metrics
progression["average"] = progression["total_runs"] / progression["dismissals"]
progression["strike_rate"] = (progression["total_runs"] / progression["total_balls"]) * 100
progression["runs_per_match"] = progression["total_runs"] / progression["matches"]

# Save
progression.to_csv("data/processed/samson_match_progression.csv", index=False)

print("Progression data created")
print(progression.head(10))