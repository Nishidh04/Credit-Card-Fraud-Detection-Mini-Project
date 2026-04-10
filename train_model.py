import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from lightgbm import LGBMClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE

print("✅ Starting training script...")

# ✅ Check dataset
DATA_PATH = "dataset/creditcard.csv"

if not os.path.exists(DATA_PATH):
    print("❌ Dataset not found at:", DATA_PATH)
    exit()

print("✅ Dataset found")

# ✅ Load dataset
data = pd.read_csv(DATA_PATH)
print("✅ Dataset loaded")

X = data.drop("Class", axis=1)
y = data["Class"]

print("Class distribution:")
print(y.value_counts())

# ✅ Scale ONLY Amount and Time
scaler = StandardScaler()
X[['Time', 'Amount']] = scaler.fit_transform(X[['Time', 'Amount']])
print("✅ Scaling done")

# ✅ Handle imbalance
smote = SMOTE(random_state=42)
X_res, y_res = smote.fit_resample(X, y)
print("✅ SMOTE applied")

# ✅ Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_res, y_res, test_size=0.2, random_state=42
)
print("✅ Data split")

# ✅ Train Random Forest
rf_model = RandomForestClassifier(
    n_estimators=50,
    random_state=42,
    class_weight="balanced"
)
rf_model.fit(X_train, y_train)
print("✅ Random Forest trained")

# ✅ Train LightGBM
lgbm_model = LGBMClassifier(
    n_estimators=100,
    num_leaves=31,
    learning_rate=0.1,
    random_state=42,
    n_jobs=-1
)
lgbm_model.fit(X_train, y_train)
print("✅ LightGBM trained")

# ✅ Train SVM (smaller subset to avoid freeze)
svm_model = SVC(kernel="rbf", probability=True)
svm_model.fit(X_train[:10000], y_train[:10000])
print("✅ SVM trained")

# ✅ Save models
os.makedirs("models", exist_ok=True)

joblib.dump(rf_model, "models/rf_model.pkl")
joblib.dump(lgbm_model, "models/lgbm_model.pkl")
joblib.dump(svm_model, "models/svm_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")

print("✅✅ MODELS SAVED SUCCESSFULLY ✅✅")