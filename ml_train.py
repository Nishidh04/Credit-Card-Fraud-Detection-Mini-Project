import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from lightgbm import LGBMClassifier
from sklearn.svm import SVC
from imblearn.over_sampling import SMOTE
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

LOGS = []
METRICS = {}

def log(msg):
    LOGS.append(msg)

def calculate_metrics(y_true, y_pred, model_name):
    """Calculate comprehensive metrics for a model"""
    try:
        accuracy = accuracy_score(y_true, y_pred)
        precision = precision_score(y_true, y_pred)
        recall = recall_score(y_true, y_pred)
        f1 = f1_score(y_true, y_pred)
        
        metrics = {
            'Accuracy': round(accuracy, 4),
            'Precision': round(precision, 4),
            'Recall': round(recall, 4),
            'F1': round(f1, 4)
        }
        
        log(f"{model_name} - Accuracy: {metrics['Accuracy']}, Precision: {metrics['Precision']}, Recall: {metrics['Recall']}, F1: {metrics['F1']}")
        return metrics
    except Exception as e:
        log(f"Error calculating metrics for {model_name}: {str(e)}")
        return {'Accuracy': 0, 'Precision': 0, 'Recall': 0, 'F1': 0}

def train_all_models():
    LOGS.clear()
    METRICS.clear()

    try:
        log("Loading dataset...")
        data = pd.read_csv("dataset/creditcard.csv")
        log(f"Dataset loaded: {len(data)} rows")

        X = data.drop("Class", axis=1)
        y = data["Class"]

        # Scale Time & Amount
        log("Scaling features...")
        scaler = StandardScaler()
        X[['Time', 'Amount']] = scaler.fit_transform(X[['Time', 'Amount']])
        joblib.dump(scaler, "models/scaler.pkl")

        log("Applying SMOTE for balanced data...")
        smote = SMOTE(random_state=42)
        X, y = smote.fit_resample(X, y)
        log(f"Data balanced: {len(X)} samples")

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        log(f"Data split: {len(X_train)} training, {len(X_test)} testing")

        os.makedirs("models", exist_ok=True)

        # ============ Logistic Regression ============
        log("Training Logistic Regression...")
        lr = LogisticRegression(max_iter=1000, random_state=42)
        lr.fit(X_train, y_train)
        lr_pred = lr.predict(X_test)
        METRICS["Logistic Regression"] = calculate_metrics(y_test, lr_pred, "Logistic Regression")
        joblib.dump(lr, "models/logistic.pkl")

        # ============ Random Forest ============
        log("Training Random Forest...")
        rf = RandomForestClassifier(
            n_estimators=50,
            max_depth=10,
            n_jobs=-1,
            random_state=42
        )
        rf.fit(X_train, y_train)
        rf_pred = rf.predict(X_test)
        METRICS["Random Forest"] = calculate_metrics(y_test, rf_pred, "Random Forest")
        joblib.dump(rf, "models/rf.pkl")

        # ============ LightGBM ============
        log("Training LightGBM...")
        lgbm = LGBMClassifier(
            n_estimators=100,
            num_leaves=31,
            learning_rate=0.1,
            n_jobs=-1,
            random_state=42
        )
        lgbm.fit(X_train, y_train)
        lgbm_pred = lgbm.predict(X_test)
        METRICS["LightGBM"] = calculate_metrics(y_test, lgbm_pred, "LightGBM")
        joblib.dump(lgbm, "models/lgbm.pkl")

        # ============ SVM (subset to avoid freeze) ============
        log("Training SVM...")
        svm = SVC(kernel="rbf", probability=True, random_state=42)
        # Use subset to avoid memory issues
        train_subset = min(8000, len(X_train))
        test_subset = min(2000, len(X_test))
        svm.fit(X_train[:train_subset], y_train[:train_subset])
        svm_pred = svm.predict(X_test[:test_subset])
        METRICS["SVM"] = calculate_metrics(y_test[:test_subset], svm_pred, "SVM")
        joblib.dump(svm, "models/svm.pkl")

        log("Training complete")
        log("✅ All models saved successfully!")

    except Exception as e:
        log(f"❌ Error during training: {str(e)}")
        import traceback
        log(traceback.format_exc())