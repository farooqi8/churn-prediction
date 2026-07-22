# Churn Prediction — Machine Learning Project

Predict customer churn using machine learning. FastAPI backend + modern React-inspired frontend.

## Features

- **ML Pipeline**: Logistic Regression, Random Forest, XGBoost comparison
- **Data**: 6,000 synthetic customer records with feature engineering
- **API**: FastAPI with real-time predictions
- **Frontend**: Modern SaaS-quality UI with animations
- **Model Performance**: 64.67% accuracy, 64.84% F1-Score

## Tech Stack

- Python, Pandas, NumPy, Scikit-learn, XGBoost
- FastAPI, Uvicorn
- HTML, CSS, JavaScript
- Joblib for model serialization

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the API
```bash
uvicorn api.main:app --reload
```

### 3. Open frontend
Open `frontend/index.html` in your browser

## Project Structure