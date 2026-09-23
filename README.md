# Student Dropout Prediction Pipeline

An end-to-end machine-learning pipeline for exploring student-performance data, engineering predictive features, training a LightGBM classifier, and tracking experiments with MLflow.

## Results

- Processed **382 student records** into **67 engineered features**.
- Reached **80% AUC-ROC** with a tuned LightGBM classifier.
- Used early stopping, hyperparameter tuning, feature importance, and MLflow experiment tracking.

## Pipeline

```text
Raw student data
  -> exploration and validation
  -> preprocessing and feature engineering
  -> train/validation split
  -> LightGBM training and tuning
  -> AUC-ROC evaluation
  -> MLflow metrics and artifacts
```

## Repository structure

```text
src/data_exploration.ipynb   Exploratory analysis
src/data_preprocessing.py    Cleaning and feature engineering
src/model/train.py           Model training and evaluation
student_data/                Source data and documentation
requirements.txt             Python dependencies
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/data_preprocessing.py
mlflow ui
python src/model/train.py
```

## Evaluation notes

- AUC-ROC is used because it evaluates ranking quality across classification thresholds.
- Results should be interpreted in the context of the small academic dataset and may not generalize to other institutions.
- The repository is an educational ML system, not a tool for making real student decisions.

## Stack

Python, Pandas, NumPy, scikit-learn, LightGBM, MLflow, Matplotlib, and Seaborn.

