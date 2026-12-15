
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR / "data" / "parkinsons.data")

df["participant_id"] = (
    df["name"].str.rsplit("_", n=1).str[0]
)

# Check participant-level labels
participant_summary = df.groupby("participant_id").agg(
    recordings=("status", "count"),
    unique_labels=("status", "nunique"),
    status=("status", "first")
)

print("\n========== PARTICIPANT SUMMARY ==========")
print(participant_summary.to_string())

print("\n========== LABEL CONSISTENCY ==========")
print("Participants:", len(participant_summary))

print(
    "Participants with inconsistent labels:",
    (participant_summary["unique_labels"] > 1).sum()
)

print("\n========== PARTICIPANT IDENTIFIERS ==========")
print(sorted(df["participant_id"].unique()))
