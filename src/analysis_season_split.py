import pandas as pd

df = pd.read_csv("data/processed/samson_match_level.csv")

all_data = []

for n in [3, 4, 5, 6]:
    df["phase_dynamic"] = df["match_number"].apply(
        lambda x: f"First {n}" if x <= n else "Rest"
    )

    grouped = df.groupby(["season", "phase_dynamic"]).agg(
        matches=("match_file", "count"),
        total_runs=("runs", "sum")
    ).reset_index()

    grouped["runs_per_match"] = grouped["total_runs"] / grouped["matches"]
    grouped["split"] = f"First {n}"

    all_data.append(grouped)

final_df = pd.concat(all_data)

final_df.to_csv("data/processed/samson_season_split.csv", index=False)

print("Created season-wise split file")