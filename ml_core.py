import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, recall_score, precision_score, f1_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from lightgbm import LGBMClassifier
from sklearn.svm import SVC
from imblearn.over_sampling import SMOTE

TRAIN_LOGS = []
METRICS = {}

def log(msg):
    TRAIN_LOGS.append(msg)

def train_models():
    global TRAIN_LOGS, METRICS
    TRAIN_LOGS.clear()
    METRICS.clear()

    log("Loading dataset...")
    data = pd.read_csv("dataset/creditcard.csv")

    X = data.drop("Class", axis=1)
    y = data["Class"]

    log("Scaling Time & Amount...")
    scaler = StandardScaler()
    X[['Time', 'Amount']] = scaler.fit_transform(X[['Time', 'Amount']])

    log("Handling imbalance using SMOTE...")
    smote = SMOTE(random_state=42)
    X, y = smote.fit_resample(X, y)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    os.makedirs("models", exist_ok=True)
    joblib.dump(scaler, "models/scaler.pkl")

    # Logistic Regression
    log("Training Logistic Regression...")
    lr = LogisticRegression(max_iter=1000)
    lr.fit(X_train, y_train)
    evaluate("Logistic Regression", lr, X_test, y_test)
    joblib.dump(lr, "models/logistic.pkl")

    # Random Forest
    log("Training Random Forest...")
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    evaluate("Random Forest", rf, X_test, y_test)
    joblib.dump(rf, "models/random_forest.pkl")

    # LightGBM
    log("Training LightGBM...")
    lgbm = LGBMClassifier(n_estimators=100, num_leaves=31, learning_rate=0.1, n_jobs=-1, random_state=42)
    lgbm.fit(X_train, y_train)
    evaluate("LightGBM", lgbm, X_test, y_test)
    joblib.dump(lgbm, "models/lgbm.pkl")

    # SVM (subset for speed)
    log("Training SVM (subset)...")
    svm = SVC(probability=True)
    svm.fit(X_train[:10000], y_train[:10000])
    evaluate("SVM", svm, X_test[:2000], y_test[:2000])
    joblib.dump(svm, "models/svm.pkl")

    log("✅ Training completed!")

def evaluate(name, model, X, y):
    preds = model.predict(X)
    METRICS[name] = {
        "Accuracy": round(accuracy_score(y, preds), 4),
        "Precision": round(precision_score(y, preds), 4),
        "Recall": round(recall_score(y, preds), 4),
        "F1": round(f1_score(y, preds), 4)
    }
    log(f"{name} → Recall: {METRICS[name]['Recall']}")