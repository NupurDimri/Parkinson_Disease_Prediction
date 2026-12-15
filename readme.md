# Parkinson's Disease Prediction Using Machine Learning

A machine-learning-based web application that predicts the likelihood of Parkinson's disease using biomedical voice measurements. The application uses a trained Random Forest model, a FastAPI backend, and a React frontend to provide predictions and display model performance.

## Table of Contents

- [Project Overview](#project-overview)
- [Objectives](#objectives)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Dataset Information](#dataset-information)
- [Machine Learning Workflow](#machine-learning-workflow)
- [Model Comparison](#model-comparison)
- [Selected Model Performance](#selected-model-performance)
- [Application Architecture](#application-architecture)
- [Installation and Setup](#installation-and-setup)
- [Running the Project](#running-the-project)
- [API Endpoints](#api-endpoints)
- [Future Enhancements](#future-enhancements)
- [Limitations and Disclaimer](#limitations-and-disclaimer)
- [References](#references)

## Project Overview

Parkinson's disease is a progressive neurological disorder that affects movement and can influence a person's voice. Changes in vocal characteristics can provide useful information for research into the early identification of the disease.

This project uses machine learning techniques to analyze 22 biomedical voice measurements and predict whether a voice recording belongs to a person with Parkinson's disease or a healthy individual.

The application provides a user-friendly interface where users can enter voice measurements, receive a prediction, view prediction probabilities, explore model evaluation results, and download a PDF report.

## Objectives

- Develop a machine learning model for Parkinson's disease prediction using voice measurements.
- Explore and preprocess the dataset before model training.
- Compare multiple machine learning algorithms.
- Evaluate models using different performance metrics.
- Develop a FastAPI backend to serve predictions.
- Build a React-based frontend for user interaction.
- Display model evaluation through performance metrics, confusion matrix, ROC curve, and Precision-Recall curve.
- Generate downloadable PDF reports of prediction results.

## Features

### 1. Voice Measurement Input

The application accepts 22 numerical voice measurements divided into five categories:

- Frequency Measurements
- Jitter Measurements
- Shimmer Measurements
- Noise and Harmonic Measurements
- Nonlinear Measurements

### 2. Parkinson's Disease Prediction

The trained Random Forest model analyzes the submitted measurements and generates a prediction.

### 3. Prediction Probabilities

The application displays the estimated probabilities for:

- Healthy
- Parkinson's Disease

### 4. Model Comparison

Five machine learning algorithms are evaluated and compared to identify the most suitable model.

### 5. Model Performance Visualization

The Model Information page displays:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- PR-AUC
- Confusion Matrix
- ROC Curve
- Precision-Recall Curve

### 6. PDF Report Generation

Users can download a PDF report containing the prediction result, estimated probabilities, date, entered voice measurements, and a disclaimer.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python, JavaScript |
| Frontend | React.js, HTML, CSS |
| Frontend Build Tool | Vite |
| Backend | FastAPI |
| API Communication | Axios |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Recharts |
| Model Storage | Joblib |
| PDF Generation | jsPDF |
| Development Environment | Visual Studio Code |

## Project Structure

```text
ParkinsonDiseasePred/
│
├── backend/
│   └── main.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   └── Navbar.css
│   │   │
│   │   ├── pages/
│   │   │   ├── Home.jsx
│   │   │   ├── Prediction.jsx
│   │   │   ├── ModelInfo.jsx
│   │   │   └── About.jsx
│   │   │
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
│
├── ml/
│   ├── data/
│   │   ├── parkinsons.data
│   │   └── parkinsons.names
│   │
│   ├── models/
│   │   ├── parkinsons_best_model.joblib
│   │   ├── model_comparison.csv
│   │   ├── model_metadata.json
│   │   └── roc_pr_curves.json
│   │
│   ├── plots/
│   ├── processed/
│   │
│   ├── check_participants.py
│   ├── eda.py
│   ├── explore_data.py
│   ├── preprocess_data.py
│   ├── train_models.py
│   └── verify_dataset.py
│
├── .gitignore
└── README.md
```

## Dataset Information

The project uses the Parkinson's Disease dataset from the UCI Machine Learning Repository.

**Dataset:** Parkinsons

**Source:** UCI Machine Learning Repository

**Link:** https://archive.ics.uci.edu/dataset/174/parkinsons

### Dataset Details

| Attribute | Value |
|---|---:|
| Total Recordings | 195 |
| Total Columns | 24 |
| Input Features | 22 |
| Target Column | status |
| Healthy Recordings | 48 |
| Parkinson's Recordings | 147 |

The dataset contains 22 biomedical voice measurements and one target variable. The `name` column identifies recordings and is not used as a model input.

The target variable `status` is interpreted as:

- 0 – Healthy
- 1 – Parkinson's Disease

## Machine Learning Workflow

### 1. Exploratory Data Analysis

Exploratory Data Analysis (EDA) is performed to understand the dataset and identify patterns.

The analysis includes:

- Dataset structure and statistical summaries.
- Missing-value verification.
- Class distribution analysis.
- Feature distributions.
- Correlation heatmap.
- Boxplots for selected features.

The generated visualizations are stored in the `ml/plots/` directory.

### 2. Data Preprocessing

The dataset is prepared for machine learning by:

- Separating input features and target labels.
- Grouping recordings using participant identifiers derived from recording names.
- Splitting the data using stratified group-aware cross-validation.
- Saving processed training and testing datasets.

A group-aware split is used to reduce the risk of recordings from the same inferred participant group appearing in both training and testing sets.

### 3. Model Training

Five machine learning algorithms are evaluated:

1. Logistic Regression
2. Random Forest
3. Support Vector Machine (SVM)
4. Decision Tree
5. K-Nearest Neighbors (KNN)

The models are compared using four-fold group-aware cross-validation.

### 4. Model Selection

Random Forest is selected based on its highest cross-validation PR-AUC score among the evaluated models.

The selected model is saved using Joblib for later use by the FastAPI backend.

### 5. Model Evaluation

The selected model is evaluated on a separate held-out test dataset.

The evaluation includes accuracy, precision, recall, F1-score, ROC-AUC, PR-AUC, and a confusion matrix.

ROC and Precision-Recall curve data are generated and made available through the backend API.

## Model Comparison

The following table shows the cross-validation results obtained during model evaluation.

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Random Forest | 0.7696 | 0.8191 | 0.8967 | 0.8531 | 0.7582 | 0.9268 |
| KNN | 0.7466 | 0.8069 | 0.8800 | 0.8376 | 0.7121 | 0.8860 |
| Logistic Regression | 0.7163 | 0.8139 | 0.8200 | 0.8155 | 0.6100 | 0.8772 |
| SVM | 0.6751 | 0.8051 | 0.7567 | 0.7746 | 0.6025 | 0.8595 |
| Decision Tree | 0.7207 | 0.7866 | 0.8717 | 0.8235 | 0.5504 | 0.7845 |

Random Forest achieved the highest cross-validation PR-AUC score of 0.9268 and was selected as the final model.

## Selected Model Performance

The selected Random Forest model achieved the following results on the held-out test dataset.

| Metric | Score |
|---|---:|
| Accuracy | 87.76% |
| Precision | 91.89% |
| Recall | 91.89% |
| F1-score | 91.89% |
| ROC-AUC | 0.9324 |
| PR-AUC | 0.9805 |

### Confusion Matrix

| Actual / Predicted | Healthy | Parkinson's |
|---|---:|---:|
| Healthy | 9 | 3 |
| Parkinson's | 3 | 34 |

The confusion matrix represents the classification results on the held-out test dataset.

## Application Architecture

The project follows a frontend-backend-machine-learning architecture.

1. The user opens the React frontend.
2. The user enters all 22 voice measurements.
3. React sends the input data to the FastAPI backend using Axios.
4. FastAPI validates and prepares the input.
5. The trained Random Forest model generates a prediction.
6. The backend returns the prediction and probability values.
7. React displays the result to the user.
8. The user can download the result as a PDF report.

## Installation and Setup

### Prerequisites

Install the following before running the project:

- Python 3.10 or later
- Node.js and npm
- Git
- Visual Studio Code

### 1. Clone the Repository

```bash
git clone https://github.com/NupurDimri/Parkinson_Disease_Prediction.git
```

Navigate to the project directory:

```bash
cd Parkinson_Disease_Prediction
```

### 2. Set Up the Python Environment

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the backend and machine learning dependencies:

```bash
pip install fastapi uvicorn pandas numpy scikit-learn matplotlib seaborn joblib
```

### 3. Set Up the Frontend

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

## Running the Project

The backend and frontend must run in separate terminals.

### 1. Start the FastAPI Backend

From the project root, activate the virtual environment if necessary:

```bash
venv\Scripts\activate
```

Start the backend:

```bash
uvicorn main:app --reload --app-dir backend
```

The backend will be available at:

http://127.0.0.1:8000

FastAPI interactive API documentation:

http://127.0.0.1:8000/docs

### 2. Start the React Frontend

Open another terminal:

```bash
cd frontend
npm run dev
```

The frontend will be available at:

http://localhost:5173

Open the frontend URL in your browser to use the application.

## API Endpoints

The FastAPI backend provides the following application endpoints:

| Method | Endpoint | Description |
|---|---|---|
| POST | `/predict` | Accepts voice measurements and returns the prediction and probabilities. |
| GET | `/model-curves` | Returns ROC and Precision-Recall curve data for model visualization. |

Interactive API testing is available through FastAPI Swagger documentation at `/docs`.

## Future Enhancements

Possible future improvements include:

- Store previous prediction records in a database.
- Add user registration and login functionality.
- Provide prediction history.
- Improve the user interface and accessibility.
- Add more model evaluation and explainability techniques.
- Support direct voice recording and automatic feature extraction.
- Evaluate the model on larger and more diverse datasets.

## Limitations and Disclaimer

This project is developed for educational and academic purposes.

The dataset contains only 195 voice recordings, and the held-out test set contains 49 recordings from 8 inferred participant groups. Therefore, the reported performance metrics may vary with different datasets and validation splits.

The application is not clinically validated and must not be used as a substitute for professional medical diagnosis, advice, or treatment.

The predictions should be interpreted only as machine-learning outputs based on the supplied measurements.

## References

1. UCI Machine Learning Repository – Parkinson's Disease Dataset: https://archive.ics.uci.edu/dataset/174/parkinsons
2. Scikit-learn Documentation: https://scikit-learn.org/stable/
3. FastAPI Documentation: https://fastapi.tiangolo.com/
4. React Documentation: https://react.dev/
5. Vite Documentation: https://vite.dev/
6. Pandas Documentation: https://pandas.pydata.org/docs/
7. NumPy Documentation: https://numpy.org/doc/

---

**Developed as an academic machine learning project.**

**Technologies:** Python | Scikit-learn | FastAPI | React.js | Vite
