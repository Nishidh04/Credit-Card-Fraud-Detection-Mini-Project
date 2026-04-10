from flask import Flask, render_template, request, jsonify
import numpy as np
import joblib
import ml_train
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/train")
def train_page():
    return render_template("train.html")

@app.route("/start-training", methods=["POST"])
def start_training():
    ml_train.train_all_models()
    return jsonify({"status": "ok"})

@app.route("/logs")
def logs():
    return jsonify(ml_train.LOGS)

@app.route("/metrics")
def metrics():
    return jsonify(ml_train.METRICS)

@app.route("/model-details")
def model_details():
    return render_template("model_details.html")

@app.route("/compare")
def compare():
    return render_template("compare.html", metrics=ml_train.METRICS)

@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "POST":
        try:
            values = [float(v) for v in request.form.values() if v.replace('.', '').replace('-', '').isdigit()]
            selected_model = request.form.get('model', 'rf')  # Default to Random Forest

            data = np.array(values).reshape(1, -1)

            # Check if model exists
            model_path = f"models/{selected_model}.pkl"
            if not os.path.exists(model_path):
                return render_template("result.html", result="⚠️ Model Not Trained", error=True)

            # Load model and scaler
            model = joblib.load(model_path)
            scaler = joblib.load("models/scaler.pkl")

            # Scale Time and Amount (indices 28 and 29)
            data_scaled = data.copy()
            data_scaled[:, [28, 29]] = scaler.transform(data[:, [28, 29]])

            prediction = model.predict(data_scaled)[0]
            prediction_proba = model.predict_proba(data_scaled)[0]

            # Get model details
            model_info = get_model_info(selected_model, model, data_scaled[0])

            result = "🚨 Fraudulent Transaction" if prediction == 1 else "✅ Legitimate Transaction"
            confidence = prediction_proba[prediction] * 100

            return render_template("result.html",
                                 result=result,
                                 confidence=f"{confidence:.1f}%",
                                 model_name=selected_model.upper(),
                                 model_info=model_info,
                                 error=False)
        except Exception as e:
            return render_template("result.html", result=f"Error: {str(e)}", error=True)

    return render_template("predict.html")

def get_model_info(model_name, model, features):
    """Get detailed information about the model's decision process"""
    info = {
        'name': model_name.upper(),
        'type': '',
        'details': []
    }

    if model_name == 'rf':
        info['type'] = 'Random Forest (Ensemble of Decision Trees)'
        # Get feature importances
        importances = model.feature_importances_
        feature_names = ['Time'] + [f'V{i}' for i in range(1, 29)] + ['Amount']
        top_features = sorted(zip(feature_names, importances), key=lambda x: x[1], reverse=True)[:5]
        info['details'] = [
            f"Uses {len(model.estimators_)} decision trees",
            f"Top features: {', '.join([f'{name} ({imp:.3f})' for name, imp in top_features])}",
            "Decision based on majority vote of all trees"
        ]

    elif model_name == 'logistic':
        info['type'] = 'Logistic Regression (Linear Classification)'
        # Get coefficients
        coefficients = model.coef_[0]
        feature_names = ['Time'] + [f'V{i}' for i in range(1, 29)] + ['Amount']
        top_features = sorted(zip(feature_names, coefficients), key=lambda x: abs(x[1]), reverse=True)[:5]
        info['details'] = [
            "Uses sigmoid function for probability calculation",
            f"Top features: {', '.join([f'{name} ({coef:.3f})' for name, coef in top_features])}",
            f"Decision threshold: {model.intercept_[0]:.3f}"
        ]

    elif model_name == 'lgbm':
        info['type'] = 'LightGBM (Gradient Boosted Decision Trees)'
        try:
            importances = model.feature_importances_
            feature_names = ['Time'] + [f'V{i}' for i in range(1, 29)] + ['Amount']
            top_features = sorted(zip(feature_names, importances), key=lambda x: x[1], reverse=True)[:5]
            top_feature_text = f"Top features: {', '.join([f'{name} ({imp:.3f})' for name, imp in top_features])}"
        except Exception:
            top_feature_text = "Feature importance details unavailable"
        info['details'] = [
            "Uses gradient boosting with leaf-wise tree growth",
            top_feature_text,
            f"Number of boosting rounds: {getattr(model, 'n_estimators_', getattr(model, 'n_estimators', 'N/A'))}"
        ]

    elif model_name == 'svm':
        info['type'] = 'Support Vector Machine (RBF Kernel)'
        info['details'] = [
            "Uses RBF (Radial Basis Function) kernel",
            f"Number of support vectors: {model.n_support_.sum() if hasattr(model, 'n_support_') else 'N/A'}",
            "Creates non-linear decision boundary"
        ]

    return info

@app.errorhandler(404)
def page_not_found(e):
    return render_template("home.html"), 404

@app.errorhandler(500)
def internal_error(e):
    return render_template("home.html"), 500

if __name__ == "__main__":
    app.run(debug=True)