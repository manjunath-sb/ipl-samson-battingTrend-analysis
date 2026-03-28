import pandas as pd

df = pd.read_csv("data/processed/samson_match_level.csv")

all_summaries = []

for n in [3, 4, 5, 6]:
    df["phase_dynamic"] = df["match_number"].apply(
        lambda x: f"First {n}" if x <= n else "Rest"
    )

    summary = df.groupby("phase_dynamic").agg(
        matches=("match_file", "count"),
        total_runs=("runs", "sum"),
        dismissals=("dismissed", "sum")
    ).reset_index()

    summary["average"] = summary["total_runs"] / summary["dismissals"]
    summary["split"] = f"First {n}"

    all_summaries.append(summary)

final_df = pd.concat(all_summaries)

final_df.to_csv("data/processed/samson_split_comparison.csv", index=False)

print("Split comparison file created")
print(final_df)