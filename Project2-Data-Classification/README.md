# Project 2: Data Classification Using AI 📊

## Description
A supervised learning pipeline using the Iris dataset and the
K-Nearest Neighbors algorithm. Includes feature scaling,
train-test split, model training, and evaluation using
Confusion Matrix and F1 Score.

## How to Run
```bash
pip install scikit-learn
python classifier.py
```

## Key Concepts
- Iris Dataset: 150 samples, 3 classes, 4 features
- StandardScaler: Mean=0, Variance=1
- KNN Algorithm: Proximity Principle (k=5)
- Evaluation: Confusion Matrix, F1 Score

## Technologies Used
- Python
- scikit-learn

## Expected Output
```
[1] Loading Iris Dataset...
    Samples: 150, Features: 4, Classes: 3
    Classes: ['setosa', 'versicolor', 'virginica']
[2] Applying StandardScaler (Mean=0, Variance=1)...
[3] Splitting Data: 80% Train / 20% Test...
[4] Training KNN Classifier (k=5)...
[5] Evaluating Model...
--- Confusion Matrix ---
--- Classification Report (F1 Score) ---
--- Live Prediction Demo ---
Predicted Species: setosa
```