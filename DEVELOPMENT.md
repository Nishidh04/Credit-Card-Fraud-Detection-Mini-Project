# 🛠️ Development & Customization Guide

## Project Structure Overview

```
Nishidh/
├── app.py                      # Main Flask application
├── ml_train.py                # ML training utilities
├── train_model.py             # Additional training script
├── ml_core.py                 # ML core functions
├── config.py                  # Configuration (NEW)
├── requirements.txt           # Python dependencies
├── dataset/
│   └── creditcard.csv         # Credit card fraud dataset
├── models/                    # Trained model files (generated)
├── static/
│   ├── app.js                # JavaScript utilities
│   └── style.css             # Custom CSS styling
├── templates/
│   ├── base.html             # Base template with Bootstrap (NEW)
│   ├── home.html             # Home page
│   ├── index.html            # Getting started guide
│   ├── predict.html          # Prediction form
│   ├── result.html           # Result display
│   ├── train.html            # Training interface
│   └── compare.html          # Model comparison
├── README.md                 # Main documentation (UPDATED)
├── QUICKSTART.md             # Quick start guide (NEW)
└── ENHANCEMENTS.md           # Enhancement summary (NEW)
```

---

## 🎨 Customizing Colors

### Edit `templates/base.html`

Find the CSS variables section and modify:

```css
:root {
    --primary-color: #2c3e50;    /* Dark blue */
    --secondary-color: #e74c3c;  /* Red alerts */
    --accent-color: #3498db;     /* Bright blue */
}
```

### Common Color Values

- **Professional Blues**: #2c3e50, #34495e, #3498db
- **Modern Reds**: #e74c3c, #c0392b, #e67e22
- **Fresh Greens**: #27ae60, #2ecc71, #16a085
- **Warning Oranges**: #f39c12, #d68910, #e67e22

---

## 🎯 Modifying HTML Templates

### Example: Changing Home Page Text

Edit `templates/home.html`:

```html
<div class="hero-title">
    <i class="bi bi-shield-lock"></i> Your New Title Here
</div>
<div class="hero-subtitle">
    Your new subtitle description
</div>
```

### Available Bootstrap Icons

Use any Bootstrap Icon in format: `<i class="bi bi-icon-name"></i>`

Common ones:
- `bi-house` - Home
- `bi-search` - Search
- `bi-chart-bar` - Charts
- `bi-gear` - Settings
- `bi-play` - Play/Start
- `bi-check-circle` - Success
- `bi-exclamation-triangle` - Warning

Full list: https://icons.getbootstrap.com

---

## 📊 Adding New Routes

### In `app.py`

```python
@app.route("/new-page")
def new_page():
    return render_template("new_page.html", data={"key": "value"})

@app.route("/api/new-data", methods=["GET", "POST"])
def api_new_data():
    return jsonify({"status": "success", "data": []})
```

---

## 🎨 Creating New Templates

### 1. Create `templates/new_template.html`

```html
{% extends "base.html" %}

{% block title %}New Page Title{% endblock %}

{% block extra_css %}
<style>
    .my-custom-style {
        color: var(--accent-color);
    }
</style>
{% endblock %}

{% block content %}
<div class="container container-main">
    <div class="card">
        <div class="card-header">
            <h5 class="mb-0"><i class="bi bi-icon-name"></i> Page Title</h5>
        </div>
        <div class="card-body">
            <!-- Your content here -->
        </div>
    </div>
</div>
{% endblock %}

{% block extra_js %}
<script>
    // Your JavaScript code
</script>
{% endblock %}
```

---

## 🔧 Modifying ML Models

### In `ml_train.py`

**Change Random Forest Parameters:**
```python
rf = RandomForestClassifier(
    n_estimators=100,      # More trees = better but slower
    max_depth=15,          # Deeper trees = more complex
    min_samples_split=5,   # Minimum samples to split
    n_jobs=-1              # Use all CPU cores
)
```

**Add New Model:**
```python
from sklearn.ensemble import GradientBoostingClassifier

# In train_all_models() function:
log("Training Gradient Boosting...")
gb = GradientBoostingClassifier(n_estimators=50)
gb.fit(X_train, y_train)
gb_pred = gb.predict(X_test)
METRICS["Gradient Boosting"] = calculate_metrics(y_test, gb_pred, "GB")
joblib.dump(gb, "models/gb.pkl")
```

---

## 💾 Working with Datasets

### Load Different Dataset

Edit `ml_train.py`:

```python
def train_all_models():
    # Change this line:
    data = pd.read_csv("path/to/your/dataset.csv")
    
    # If Class column has different name:
    X = data.drop("YourClassName", axis=1)
    y = data["YourClassName"]
```

### Dataset Requirements
- CSV format
- 30+ numeric features (or adjust code)
- Binary target column (0 or 1)
- No missing values (or handle them)

---

## 🚀 Performance Optimization

### 1. Caching Predictions
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route("/predict")
@cache.cached(timeout=60)  # Cache for 60 seconds
def predict():
    # Your code
```

### 2. Async Model Training
```python
import threading

def train_models_async():
    thread = threading.Thread(target=ml_train.train_all_models)
    thread.daemon = True
    thread.start()

@app.route("/start-training", methods=["POST"])
def start_training():
    train_models_async()
    return jsonify({"status": "training started"})
```

### 3. Database Caching
```python
# Store results in database instead of memory
# Install: pip install flask-sqlalchemy
```

---

## 📱 Mobile Optimization

### Add to `templates/base.html` head:
```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="theme-color" content="#3498db">
```

### Mobile CSS Breakpoints (Already included):
```css
@media (max-width: 768px) {
    /* Mobile styles */
}

@media (max-width: 1200px) {
    /* Tablet styles */
}
```

---

## 🔐 Security Enhancements

### 1. Add CSRF Protection
```python
from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect(app)

# In templates:
{{ csrf_token() }}
```

### 2. Input Validation
```python
from werkzeug.utils import secure_filename

@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files['file']
    filename = secure_filename(file.filename)
```

### 3. Rate Limiting
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)
```

---

## 📊 Adding Database Support

### 1. Install SQLAlchemy
```bash
pip install flask-sqlalchemy
```

### 2. Setup Database in `app.py`
```python
from flask_sqlalchemy import SQLAlchemy

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///fraud_detection.db'
db = SQLAlchemy(app)

class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    features = db.Column(db.String(500))
    result = db.Column(db.String(50))
    timestamp = db.Column(db.DateTime, default=datetime.now)

db.create_all()
```

---

## 🌐 Deploying to Production

### Using Gunicorn
```bash
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app

# With reload
gunicorn -w 4 -b 0.0.0.0:8000 --reload app:app
```

### Heroku Deployment
Create `Procfile`:
```
web: gunicorn app:app
```

### Docker Deployment
Create `Dockerfile`:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-b", "0.0.0.0", "app:app"]
```

---

## 🧪 Testing

### Unit Tests
```python
# tests/test_ml.py
import unittest
from ml_train import calculate_metrics

class TestMetrics(unittest.TestCase):
    def test_metrics(self):
        y_true = [0, 1, 1, 0]
        y_pred = [0, 1, 0, 0]
        metrics = calculate_metrics(y_true, y_pred, "Test")
        self.assertIsNotNone(metrics)
```

### Run Tests
```bash
python -m unittest discover tests/
```

---

## 📈 Monitoring & Logging

### Enable Detailed Logging
```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
logger.info("Application started")
```

---

## 🐛 Debugging Tips

### 1. Flask Debug Toolbar
```bash
pip install flask-debugtoolbar
```

```python
from flask_debugtoolbar import DebugToolbarExtension

toolbar = DebugToolbarExtension(app)
```

### 2. Print Debugging
```python
print("Variable value:", variable)  # Show in console
import pdb; pdb.set_trace()  # Debug breakpoint
```

### 3. Browser DevTools
- F12 to open Developer Tools
- Check Console for JavaScript errors
- Check Network tab for API calls
- Check Application tab for storage

---

## 🎯 Common Customizations

### Change Model Defaults
```python
# In app.py predict() function
# Change which model is used for predictions:
model = joblib.load("models/logistic.pkl")  # Change model
```

### Modify Training Subset
```python
# In ml_train.py
svm.fit(X_train[:4000], y_train[:4000])  # Smaller subset
```

### Change Number of Features
```python
# This requires dataset with different number of features
# Update form loop in predict.html
{% for i in range(20) %} <!-- Change from 30 -->
```

---

## 📞 Getting Help

### Check Logs
- Console output when running `python app.py`
- Browser console (F12)
- `app.log` file (if logging enabled)

### Common Errors & Fixes

| Error | Fix |
|-------|-----|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `Port already in use` | Change port in `app.py` or kill process |
| `Models not found` | Train models first on Train page |
| `Dataset not found` | Ensure `creditcard.csv` in `dataset/` folder |

---

## 💡 Tips & Best Practices

1. **Always backup your code** - Use Git or regular backups
2. **Test locally first** - Before deploying to production
3. **Use version control** - Git for tracking changes
4. **Document changes** - Keep track of modifications
5. **Keep dependencies updated** - But test compatibility
6. **Comments matter** - Add comments to complex code
7. **Commit frequently** - Small, focused commits
8. **Use virtual environments** - For dependency isolation

---

## 🎓 Learning Resources

- Flask Documentation: https://flask.palletsprojects.com/
- Bootstrap Documentation: https://getbootstrap.com/docs
- scikit-learn Docs: https://scikit-learn.org/
- Python Docs: https://docs.python.org/3/
- MDN Web Docs: https://developer.mozilla.org/

---

Happy developing! 🚀
