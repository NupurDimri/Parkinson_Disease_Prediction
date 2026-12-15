
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR / "data" / "parkinsons.data")

df["participant_id"] = (
    df["name"].str.rsplit("_", n=1).str[0]
)

print("Total recordings:", len(df))
print("Unique participant IDs:", df["participant_id"].nunique())

print("\nParticipant counts by status:")

summary = df.groupby("participant_id").agg(
    status=("status", "first"),
    recordings=("status", "count")
)

print(summary.groupby("status").agg(
    participants=("status", "size"),
    recordings=("recordings", "sum")
))

print("\nAll participant IDs:")
print(sorted(summary.index.tolist()))
