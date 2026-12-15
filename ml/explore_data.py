
from pathlib import Path
import pandas as pd

# Locate project directory
BASE_DIR = Path(__file__).resolve().parent

# Dataset path
DATASET_PATH = BASE_DIR / "data" / "parkinsons.data"

# Load dataset
df = pd.read_csv(DATASET_PATH)

# 1. Display first five records
print("\n========== FIRST FIVE RECORDS ==========")
print(df.head())

# 2. Dataset dimensions
print("\n========== DATASET SHAPE ==========")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 3. Column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# 4. Dataset information
print("\n========== DATASET INFORMATION ==========")
df.info()

# 5. Missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# 6. Duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print("Duplicates:", df.duplicated().sum())

# 7. Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

# 8. Target distribution
print("\n========== TARGET DISTRIBUTION ==========")
print(df["status"].value_counts())

print("\n========== TARGET PERCENTAGES ==========")
print(df["status"].value_counts(normalize=True) * 100)

