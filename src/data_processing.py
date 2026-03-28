import yaml
import os
import pandas as pd
from glob import glob

# -----------------------------
# Config
# -----------------------------
DATA_PATH = "data/raw/*.yaml"
OUTPUT_PATH = "data/processed/samson_match_level.csv"

SAMSON_NAMES = {"SV Samson", "Sanju Samson"}


# -----------------------------
# Helper: standardise name
# -----------------------------
def standardise_name(name):
    if name in SAMSON_NAMES:
        return "Sanju Samson"
    return name


# -----------------------------
# Process one match
# -----------------------------
def process_match(file_path):
    with open(file_path, "r") as file:
        data = yaml.safe_load(file)

    match_date = data["info"]["dates"][0]
    season = str(match_date)[:4]

    total_runs = 0
    balls = 0
    dismissed = 0
    batted = False

    for innings in data["innings"]:
        inning_data = list(innings.values())[0]

        for delivery in inning_data["deliveries"]:
            ball_key = list(delivery.keys())[0]
            ball = delivery[ball_key]

            # Get batter safely (handles both schemas)
            batter_name = ball.get("batter") or ball.get("batsman")
            if batter_name is None:
                continue

            batter = standardise_name(batter_name)

            # Only Samson
            if batter != "Sanju Samson":
                continue

            batted = True

            # Runs (strictly batsman/batter only)
            runs_data = ball["runs"]

            if "batsman" in runs_data:
                runs = runs_data["batsman"]
            elif "batter" in runs_data:
                runs = runs_data["batter"]
            else:
                runs = 0

            total_runs += runs

            # Balls faced (exclude wides)
            if "extras" in ball and "wides" in ball["extras"]:
                continue
            else:
                balls += 1

            # Dismissal (handle both formats)
            if "wicket" in ball:
                player_out = standardise_name(ball["wicket"]["player_out"])
                if player_out == "Sanju Samson":
                    dismissed = 1

            elif "wickets" in ball:
                for wicket in ball["wickets"]:
                    player_out = standardise_name(wicket["player_out"])
                    if player_out == "Sanju Samson":
                        dismissed = 1

    # Ignore matches where he did not bat
    if not batted:
        return None

    return {
        "match_file": os.path.basename(file_path),
        "date": match_date,
        "season": season,
        "player": "Sanju Samson",
        "runs": total_runs,
        "balls": balls,
        "dismissed": dismissed
    }


# -----------------------------
# Main execution
# -----------------------------
def main():
    all_files = glob(DATA_PATH)

    records = []

    for file in all_files:
        result = process_match(file)
        if result:
            records.append(result)

    df = pd.DataFrame(records)

    # Convert date properly
    df["date"] = pd.to_datetime(df["date"])

    # Sort by season + date
    df = df.sort_values(by=["season", "date"])

    # Match sequence within season
    df["match_number"] = df.groupby("season").cumcount() + 1

    # Phase split
    df["phase"] = df["match_number"].apply(
        lambda x: "First 5" if x <= 5 else "Rest"
    )

    # Save output
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print("Dataset created successfully")
    print("Total matches:", len(df))
    print(df.head())


if __name__ == "__main__":
    main()