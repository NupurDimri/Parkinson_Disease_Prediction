
from pathlib import Path
import json
import joblib
import pandas as pd
import numpy as np

from sklearn.model_selection import StratifiedGroupKFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier



from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    confusion_matrix,
    classification_report,
    roc_curve,
    precision_recall_curve
)


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

PROCESSED_DIR = BASE_DIR / "processed"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. LOAD PROCESSED DATA
# ==========================================

X_train = pd.read_csv(PROCESSED_DIR / "X_train.csv")
X_test = pd.read_csv(PROCESSED_DIR / "X_test.csv")

y_train = pd.read_csv(PROCESSED_DIR / "y_train.csv").squeeze("columns")
y_test = pd.read_csv(PROCESSED_DIR / "y_test.csv").squeeze("columns")

groups_train = pd.read_csv(
    PROCESSED_DIR / "groups_train.csv"
).squeeze("columns")

print("Training shape:", X_train.shape)
print("Testing shape:", X_test.shape)


# ==========================================
# 3. DEFINE MACHINE LEARNING MODELS
# ==========================================

models = {
    "Logistic Regression": LogisticRegression(
        max_iter=5000,
        class_weight="balanced",
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=300,
        class_weight="balanced",
        random_state=42
    ),

    "SVM": SVC(
        kernel="rbf",
        probability=True,
        class_weight="balanced",
        random_state=42
    ),

    "Decision Tree": DecisionTreeClassifier(
        class_weight="balanced",
        random_state=42
    ),

    "KNN": KNeighborsClassifier(
        n_neighbors=5,
        weights="distance"
    )
}


# ==========================================
# 4. DEFINE CROSS-VALIDATION
# ==========================================

cv = StratifiedGroupKFold(
    n_splits=4,
    shuffle=True,
    random_state=42
)

scoring = {
    "accuracy": "accuracy",
    "precision": "precision",
    "recall": "recall",
    "f1": "f1",
    "roc_auc": "roc_auc",
    "average_precision": "average_precision"
}


# ==========================================
# 5. CROSS-VALIDATION MODEL COMPARISON
# ==========================================

results = []

best_score = -1
best_name = None
best_pipeline = None

print("\n========== CROSS-VALIDATION RESULTS ==========")

for name, classifier in models.items():

    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("model", classifier)
    ])

    scores = cross_validate(
        pipeline,
        X_train,
        y_train,
        groups=groups_train,
        cv=cv,
        scoring=scoring,
        n_jobs=-1,
        error_score="raise"
    )

    mean_ap = scores["test_average_precision"].mean()

    results.append({
        "Model": name,
        "Accuracy": scores["test_accuracy"].mean(),
        "Precision": scores["test_precision"].mean(),
        "Recall": scores["test_recall"].mean(),
        "F1 Score": scores["test_f1"].mean(),
        "ROC-AUC": scores["test_roc_auc"].mean(),
        "PR-AUC": mean_ap
    })

    print(f"\nModel: {name}")

    for metric in scoring:
        values = scores[f"test_{metric}"]

        print(
            f"{metric}: "
            f"{values.mean():.4f} "
            f"+/- {values.std():.4f}"
        )

    if mean_ap > best_score:
        best_score = mean_ap
        best_name = name
        best_pipeline = pipeline


# ==========================================
# 6. DISPLAY MODEL COMPARISON
# ==========================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="PR-AUC",
    ascending=False
)

print("\n========== MODEL COMPARISON ==========")
print(results_df.to_string(index=False))

results_df.to_csv(
    MODEL_DIR / "model_comparison.csv",
    index=False
)


# ==========================================
# 7. TRAIN SELECTED MODEL
# ==========================================

print("\n========== SELECTED MODEL ==========")

print("Best model based on CV PR-AUC:", best_name)
print("Mean CV PR-AUC:", round(best_score, 4))

best_pipeline.fit(X_train, y_train)


# ==========================================
# 8. FINAL TEST EVALUATION
# ==========================================

y_pred = best_pipeline.predict(X_test)

y_probability = best_pipeline.predict_proba(X_test)[:, 1]

print("\n========== FINAL TEST RESULTS ==========")

print("Model:", best_name)

print("Accuracy:",
      round(accuracy_score(y_test, y_pred), 4))

print("Precision:",
      round(precision_score(y_test, y_pred, zero_division=0), 4))

print("Recall:",
      round(recall_score(y_test, y_pred, zero_division=0), 4))

print("F1 Score:",
      round(f1_score(y_test, y_pred, zero_division=0), 4))

print("ROC-AUC:",
      round(roc_auc_score(y_test, y_probability), 4))

print("PR-AUC:",
      round(average_precision_score(y_test, y_probability), 4))



# ==========================================
# 9. GENERATE ROC AND PRECISION-RECALL CURVES
# ==========================================

# ROC Curve
fpr, tpr, roc_thresholds = roc_curve(
    y_test,
    y_probability
)

# Precision-Recall Curve
precision_values, recall_values, pr_thresholds = precision_recall_curve(
    y_test,
    y_probability
)

# Calculate AUC values
roc_auc = roc_auc_score(y_test, y_probability)
pr_auc = average_precision_score(y_test, y_probability)

# Store curve data

curve_data = {
    "model_name": best_name,
    "roc_curve": {
        "fpr": fpr.tolist(),
        "tpr": tpr.tolist(),
        "thresholds": [
            float(value) if np.isfinite(value) else None
            for value in roc_thresholds
        ],
        "auc": float(roc_auc)
    },
    "precision_recall_curve": {
        "precision": precision_values.tolist(),
        "recall": recall_values.tolist(),
        "thresholds": [
            float(value) if np.isfinite(value) else None
            for value in pr_thresholds
        ],
        "auc": float(pr_auc)
    }
}


# Save JSON file
curve_path = MODEL_DIR / "roc_pr_curves.json"

with open(curve_path, "w") as file:
    json.dump(curve_data, file, indent=4)

print("\nROC and Precision-Recall curve data saved!")
print("Curve data path:", curve_path)


# ==========================================
# 9. CONFUSION MATRIX AND REPORT
# ==========================================

print("\n========== CONFUSION MATRIX ==========")

cm = confusion_matrix(y_test, y_pred)

print(cm)

print("\n========== CLASSIFICATION REPORT ==========")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Healthy", "Parkinson's"],
        zero_division=0
    )
)


# ==========================================
# 10. SAVE BEST MODEL
# ==========================================

model_path = MODEL_DIR / "parkinsons_best_model.joblib"

joblib.dump(best_pipeline, model_path)

metadata = {
    "model_name": best_name,
    "selection_metric": "Cross-validation PR-AUC",
    "cv_pr_auc": float(best_score),
    "features": X_train.columns.tolist()
}

with open(MODEL_DIR / "model_metadata.json", "w") as file:
    json.dump(metadata, file, indent=4)

print("\n========== MODEL SAVED ==========")
print("Model path:", model_path)
print("Metadata saved successfully!")

print("\nModel training and evaluation completed!")

