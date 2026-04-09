# Quick Start Guide

## 🚀 Starting the Application

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Flask App
```bash
python app.py
```

### Step 3: Open in Browser
Navigate to: `http://localhost:5000`

---

## 📋 First Time Setup

1. **Home Page** - Overview of the system
2. **Train Models** - Click "Start Training" to train all models (2-5 minutes)
3. **Predict** - Test fraud detection with transaction features
4. **Compare** - View performance metrics of all models

---

## ⚡ Quick Features

### Keyboard Shortcuts
- `Ctrl+S`: Submit form
- `Ctrl+L`: Load sample data

### Interactive Elements
- **Live Training Logs**: Real-time progress during model training
- **Performance Charts**: Visual comparison of models
- **Sample Data Button**: Auto-fill test values
- **Navigation**: Easy-to-use top menu

---

## 📊 Understanding Results

### Prediction Result Page
- **✅ Legitimate Transaction**: Approved for processing
- **🚨 Fraudulent Transaction**: Flagged for review/verification

### Model Comparison
- **Accuracy**: Overall correctness
- **Precision**: Detection accuracy of fraud
- **Recall**: Coverage of actual fraud
- **F1 Score**: Balanced metric

---

## 🆘 Troubleshooting

### Models not found error
→ Train models first from the Train page

### Form validation errors
→ Ensure all 30 features are filled with numeric values

### Slow performance
→ Reduce dataset size or train on a faster machine

### Port already in use
→ Change port in `app.py`: `app.run(debug=True, port=5001)`

---

## 📁 File Structure

```
Nishidh/
├── app.py                  # Main Flask application
├── ml_train.py            # Model training utilities
├── requirements.txt       # Python dependencies
├── dataset/
│   └── creditcard.csv     # Training dataset
├── models/                # Trained models (created after training)
├── static/
│   ├── app.js            # JavaScript utilities
│   └── style.css         # Custom styling
└── templates/
    ├── base.html         # Base template
    ├── home.html         # Home page
    ├── index.html        # Getting started
    ├── predict.html      # Prediction form
    ├── result.html       # Prediction results
    ├── train.html        # Training interface
    └── compare.html      # Model comparison
```

---

## 🎯 Next Steps

1. **Train Models**: Establish baseline performance
2. **Test Predictions**: Try different transaction scenarios
3. **Compare Models**: Understand model strengths/weaknesses
4. **Customize**: Modify parameters in `ml_train.py` for experimentation
5. **Deploy**: Use Gunicorn for production deployment

---

## 📞 Support

Check README.md for detailed documentation.
