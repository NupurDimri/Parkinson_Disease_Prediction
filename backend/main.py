
import json
from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    BASE_DIR / "ml" / "models" / "parkinsons_best_model.joblib"
)

CURVE_PATH = (
    BASE_DIR / "ml" / "models" / "roc_pr_curves.json"
)


# ==========================================
# 2. LOAD TRAINED MODEL
# ==========================================

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Trained model not found: {MODEL_PATH}"
    )

model = joblib.load(MODEL_PATH)


# ==========================================
# 3. CREATE FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="Parkinson's Disease Prediction API",
    description="API for predicting Parkinson's disease using voice measurements.",
    version="1.0.0"
)


# ==========================================
# 4. CORS CONFIGURATION
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# 5. INPUT DATA STRUCTURE
# ==========================================

class ParkinsonInput(BaseModel):

    MDVP_Fo: float = Field(..., alias="MDVP:Fo(Hz)")
    MDVP_Fhi: float = Field(..., alias="MDVP:Fhi(Hz)")
    MDVP_Flo: float = Field(..., alias="MDVP:Flo(Hz)")

    MDVP_Jitter: float = Field(..., alias="MDVP:Jitter(%)")
    MDVP_Jitter_Abs: float = Field(..., alias="MDVP:Jitter(Abs)")
    MDVP_RAP: float = Field(..., alias="MDVP:RAP")
    MDVP_PPQ: float = Field(..., alias="MDVP:PPQ")
    Jitter_DDP: float = Field(..., alias="Jitter:DDP")

    MDVP_Shimmer: float = Field(..., alias="MDVP:Shimmer")
    MDVP_Shimmer_dB: float = Field(..., alias="MDVP:Shimmer(dB)")
    Shimmer_APQ3: float = Field(..., alias="Shimmer:APQ3")
    Shimmer_APQ5: float = Field(..., alias="Shimmer:APQ5")
    MDVP_APQ: float = Field(..., alias="MDVP:APQ")
    Shimmer_DDA: float = Field(..., alias="Shimmer:DDA")

    NHR: float
    HNR: float

    RPDE: float
    DFA: float
    spread1: float
    spread2: float
    D2: float
    PPE: float

    model_config = {
        "populate_by_name": True
    }


# ==========================================
# 6. HOME ENDPOINT
# ==========================================

@app.get("/")
def home():

    return {
        "message": "Parkinson's Disease Prediction API is running!"
    }


# ==========================================
# 7. HEALTH CHECK ENDPOINT
# ==========================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model_loaded": True
    }


# ==========================================
# 8. PREDICTION ENDPOINT
# ==========================================

@app.post("/predict")
def predict(data: ParkinsonInput):

    try:
        input_data = pd.DataFrame(
            [data.model_dump(by_alias=True)]
        )

        # Predict class
        prediction = int(model.predict(input_data)[0])

        # Get prediction probability
        probabilities = model.predict_proba(input_data)[0]

        parkinsons_probability = float(probabilities[1])
        healthy_probability = float(probabilities[0])

        result = (
            "Parkinson's Detected"
            if prediction == 1
            else "Healthy"
        )

        return {
            "prediction": prediction,
            "result": result,
            "healthy_probability": round(
                healthy_probability * 100, 2
            ),
            "parkinsons_probability": round(
                parkinsons_probability * 100, 2
            ),
            "message": "This is an ML-based prediction, not a medical diagnosis."
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )


# ==========================================
# 9. ROC AND PRECISION-RECALL CURVE ENDPOINT
# ==========================================

@app.get("/model-curves")
def get_model_curves():

    if not CURVE_PATH.exists():

        raise HTTPException(
            status_code=404,
            detail="Model curve data not found. Please train the model first."
        )

    try:

        with open(CURVE_PATH, "r") as file:
            curve_data = json.load(file)

        return curve_data

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Unable to load curve data: {str(error)}"
        )
