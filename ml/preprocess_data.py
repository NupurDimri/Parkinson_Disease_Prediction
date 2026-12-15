
from pathlib import Path

import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "data" / "parkinsons.data"
PROCESSED_DIR = BASE_DIR / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv(DATASET_PATH)

print("Original dataset shape:", df.shape)


# ==========================================
# 3. EXTRACT PARTICIPANT IDENTIFIERS
# ==========================================

df["participant_id"] = (
    df["name"].str.rsplit("_", n=1).str[0]
)


# ==========================================
# 4. SEPARATE FEATURES, TARGET AND GROUPS
# ==========================================

X = df.drop(
    columns=["name", "status", "participant_id"]
)

y = df["status"]

groups = df["participant_id"]

print("\nTotal features:", X.shape[1])
print("Total participants:", groups.nunique())


# ==========================================
# 5. STRATIFIED GROUP SPLITTING
# ==========================================

splitter = StratifiedGroupKFold(
    n_splits=4,
    shuffle=True,
    random_state=42
)

# Use the first fold as our initial holdout test set
train_indices, test_indices = next(
    splitter.split(X, y, groups)
)

X_train = X.iloc[train_indices].copy()
X_test = X.iloc[test_indices].copy()

y_train = y.iloc[train_indices].copy()
y_test = y.iloc[test_indices].copy()

groups_train = groups.iloc[train_indices].copy()
groups_test = groups.iloc[test_indices].copy()


# ==========================================
# 6. VERIFY PARTICIPANT SEPARATION
# ==========================================

train_participants = set(groups_train)
test_participants = set(groups_test)

overlap = train_participants.intersection(
    test_participants
)

assert len(overlap) == 0, "Participant leakage detected!"

assert set(y_train.unique()) == {0, 1}, (
    "Training data must contain both classes"
)

assert set(y_test.unique()) == {0, 1}, (
    "Testing data must contain both classes"
)


# ==========================================
# 7. SAVE PROCESSED DATA
# ==========================================

X_train.to_csv(
    PROCESSED_DIR / "X_train.csv",
    index=False
)

X_test.to_csv(
    PROCESSED_DIR / "X_test.csv",
    index=False
)

y_train.to_csv(
    PROCESSED_DIR / "y_train.csv",
    index=False
)

y_test.to_csv(
    PROCESSED_DIR / "y_test.csv",
    index=False
)

groups_train.to_csv(
    PROCESSED_DIR / "groups_train.csv",
    index=False
)

groups_test.to_csv(
    PROCESSED_DIR / "groups_test.csv",
    index=False
)


# ==========================================
# 8. DISPLAY RESULTS
# ==========================================

print("\n========== PREPROCESSING RESULTS ==========")

print("\nTraining data shape:", X_train.shape)
print("Testing data shape:", X_test.shape)

print("\nTraining participants:", groups_train.nunique())
print("Testing participants:", groups_test.nunique())

print("\nTraining class distribution:")
print(y_train.value_counts().sort_index())

print("\nTesting class distribution:")
print(y_test.value_counts().sort_index())

print("\nTraining class percentages:")
print((y_train.value_counts(normalize=True) * 100).sort_index())

print("\nTesting class percentages:")
print((y_test.value_counts(normalize=True) * 100).sort_index())

print("\nParticipant overlap:", len(overlap))

print("\nTraining feature columns:", len(X_train.columns))
print("Testing feature columns:", len(X_test.columns))

print("\nProcessed files saved in:", PROCESSED_DIR)

print("\nPreprocessing completed successfully!")
