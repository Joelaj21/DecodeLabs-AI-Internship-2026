# Project 2: Data Classification Using AI
# DecodeLabs Industrial Training | Batch 2026

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

def main():
    print("=" * 40)
    print("  DecodeLabs - Data Classification")
    print("=" * 40)

    # PHASE 1: INPUT - Load the Iris Dataset
    print("\n[1] Loading Iris Dataset...")
    iris = load_iris()
    X, y = iris.data, iris.target
    print(f"    Samples: {X.shape[0]}, Features: {X.shape[1]}, Classes: {len(iris.target_names)}")
    print(f"    Classes: {list(iris.target_names)}")

    # PHASE 2: PROCESS - Scaling + Splitting
    print("\n[2] Applying StandardScaler (Mean=0, Variance=1)...")
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    print("[3] Splitting Data: 80% Train / 20% Test...")
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, shuffle=True
    )

    # PHASE 3: KNN Algorithm
    print("[4] Training KNN Classifier (k=5)...")
    model = KNeighborsClassifier(n_neighbors=5)
    model.fit(X_train, y_train)

    # PHASE 4: OUTPUT - Validation
    print("\n[5] Evaluating Model...")
    predictions = model.predict(X_test)

    print("\n--- Confusion Matrix ---")
    print(confusion_matrix(y_test, predictions))

    print("\n--- Classification Report (F1 Score) ---")
    print(classification_report(y_test, predictions, target_names=iris.target_names))

    # Live Prediction Demo
    print("--- Live Prediction Demo ---")
    sample = [[5.1, 3.5, 1.4, 0.2]]
    sample_scaled = scaler.transform(sample)
    prediction = model.predict(sample_scaled)
    print(f"Input: {sample[0]}")
    print(f"Predicted Species: {iris.target_names[prediction[0]]}")

if __name__ == "__main__":
    main()