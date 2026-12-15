
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "parkinsons.data"
PLOT_DIR = BASE_DIR / "plots"

PLOT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(DATASET_PATH)

# Plot styling
sns.set_theme(style="whitegrid")

# Remove identifier from numerical analysis
features = df.drop(columns=["name", "status"])
target = df["status"]

# ----------------------------------
# 1. Target Distribution
# ----------------------------------

plt.figure(figsize=(7, 5))

sns.countplot(data=df, x="status")

plt.title("Parkinson's Disease Class Distribution")
plt.xlabel("Status (0 = Healthy, 1 = Parkinson's)")
plt.ylabel("Number of Recordings")

plt.tight_layout()
plt.savefig(PLOT_DIR / "class_distribution.png", dpi=300)
plt.show()


# ----------------------------------
# 2. Feature Distributions
# ----------------------------------

selected_features = [
    "MDVP:Fo(Hz)",
    "MDVP:Jitter(%)",
    "MDVP:Shimmer",
    "HNR",
    "PPE",
    "spread1"
]

for feature in selected_features:

    plt.figure(figsize=(7, 5))

    sns.histplot(data=df, x=feature, hue="status",
                 kde=True, element="step")

    plt.title(f"Distribution of {feature}")
    plt.tight_layout()

    filename = feature.replace(":", "_").replace("/", "_")
    plt.savefig(PLOT_DIR / f"{filename}_distribution.png", dpi=300)
    plt.show()


# ----------------------------------
# 3. Correlation Heatmap
# ----------------------------------

plt.figure(figsize=(16, 12))

correlation = features.corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.3
)

plt.title("Feature Correlation Heatmap")
plt.tight_layout()

plt.savefig(PLOT_DIR / "correlation_heatmap.png", dpi=300)
plt.show()


# ----------------------------------
# 4. Boxplots: Healthy vs Parkinson's
# ----------------------------------

boxplot_features = [
    "MDVP:Fo(Hz)",
    "MDVP:Jitter(%)",
    "MDVP:Shimmer",
    "HNR",
    "PPE",
    "spread1"
]

for feature in boxplot_features:

    plt.figure(figsize=(7, 5))

    sns.boxplot(data=df, x="status", y=feature)

    plt.title(f"{feature}: Healthy vs Parkinson's")
    plt.xlabel("Status (0 = Healthy, 1 = Parkinson's)")
    plt.ylabel(feature)

    plt.tight_layout()

    filename = feature.replace(":", "_").replace("/", "_")
    plt.savefig(PLOT_DIR / f"{filename}_boxplot.png", dpi=300)
    plt.show()


# ----------------------------------
# 5. Participant Count
# ----------------------------------

df["participant_id"] = df["name"].str.rsplit("_", n=1).str[0]

print("\n========== PARTICIPANT ANALYSIS ==========")

print("Unique participants:", df["participant_id"].nunique())

print("\nRecordings per participant:")
print(df.groupby("participant_id").size().value_counts().sort_index())

print("\nEDA completed successfully!")
print("Charts saved inside:", PLOT_DIR)

