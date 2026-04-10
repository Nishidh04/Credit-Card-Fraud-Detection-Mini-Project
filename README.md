# 💳 Credit Card Fraud Detection System

An advanced machine learning-powered web application for detecting fraudulent credit card transactions in real-time using ensemble learning techniques.

## 🌟 Features

### Core Features
- **Multiple ML Models**: Logistic Regression, Random Forest, LightGBM, and SVM
- **Real-time Predictions**: Instant fraud detection on transactions
- **Model Comparison**: Detailed performance metrics and visualizations
- **SMOTE Balancing**: Handles imbalanced dataset effectively
- **Responsive UI**: Beautiful Bootstrap-based interface

### Interactive Features
- 📊 **Live Charts**: Compare model performance with Chart.js visualizations
- 🎯 **Real-time Training Progress**: Watch model training with live logs
- 🎨 **Modern Design**: Gradient backgrounds, smooth animations, and transitions
- 📱 **Mobile Responsive**: Fully responsive design for all devices
- ♿ **Accessible**: WCAG compliant with proper contrast and keyboard navigation
- 🔔 **Notifications**: Toast notifications for user feedback

### Model Features
- **Accuracy Metrics**: Displays Accuracy, Precision, Recall, F1 Score
- **Feature Scaling**: StandardScaler for Time and Amount features
- **Data Balancing**: SMOTE for handling imbalanced fraud data
- **Ensemble Learning**: Multiple models for robust predictions

## 📋 Project Structure

```
Nishidh/
├── app.py                  # Flask application main file
├── ml_core.py             # ML core functionality
├── ml_train.py            # Model training utilities
├── train_model.py         # Training script
├── requirements.txt       # Python dependencies
├── dataset/
│   └── creditcard.csv     # Credit card dataset
├── models/                # Trained models directory
├── static/
│   ├── app.js            # Enhanced JavaScript utilities
│   └── style.css         # Custom CSS styling
└── templates/
    ├── base.html         # Base template with Bootstrap
    ├── home.html         # Home page
    ├── predict.html      # Prediction form page
    ├── result.html       # Prediction results page
    ├── train.html        # Model training page
    └── compare.html      # Model comparison page
```

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- pip package manager
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation

1. **Clone or navigate to the project directory**
   ```bash
   cd Nishidh
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:5000`

## 📊 Usage Guide

### 1. Train Models
- Navigate to **Train Models** page
- Click **Start Training** button
- Monitor real-time training logs
- Once complete, models are saved in `models/` directory

### 2. Make Predictions
- Go to **Predict** page
- Enter 30 transaction features
- Click **Predict Transaction**
- View results (Fraudulent/Legitimate)

**Quick Tips:**
- Use **Sample Data** button to fill test values
- All 30 features are required
- Results are instant after clicking predict

### 3. Compare Models
- Navigate to **Compare** page
- View all trained models side-by-side
- See interactive charts showing:
  - Accuracy comparison
  - Precision comparison
  - Recall comparison
  - F1 Score comparison
- View detailed metrics table

## 🧠 Machine Learning Models

### Logistic Regression
- **Type**: Linear classifier
- **Best for**: Baseline and interpretability
- **Pros**: Fast, interpretable
- **Cons**: Limited to linear relationships

### Random Forest
- **Type**: Ensemble tree-based
- **Best for**: Balanced performance
- **Pros**: Handles non-linear patterns, robust
- **Cons**: Slower than LR

### Support Vector Machine (SVM)
- **Type**: Kernel-based classifier
- **Best for**: Complex patterns
- **Pros**: Powerful for high-dimensional data
- **Cons**: Computationally intensive

## 📈 Performance Metrics

The system evaluates models using:

- **Accuracy**: Overall correctness (true predictions / total)
- **Precision**: Fraud detection accuracy (true frauds / detected frauds)
- **Recall**: Fraud catch rate (true frauds / actual frauds)
- **F1 Score**: Harmonic mean of precision and recall

## 🎨 User Interface Highlights

### Bootstrap Integration
- Responsive layout with Bootstrap 5.3
- Professional navbar with navigation
- Beautiful card-based components
- Custom gradient backgrounds

### Interactive Elements
- Animated page transitions
- Hover effects on cards and buttons
- Real-time progress indicators
- Live training console
- Interactive charts with Chart.js

### Accessibility
- Semantic HTML5
- ARIA labels and roles
- Keyboard shortcuts:
  - `Ctrl+S`: Submit form
  - `Ctrl+L`: Load sample data
- High contrast colors

## ⚙️ Technical Stack

### Backend
- **Framework**: Flask 2.x
- **ML Libraries**: scikit-learn, imbalanced-learn
- **Data Processing**: pandas, numpy
- **Model Serialization**: joblib

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Custom animations and gradients
- **JavaScript**: Vanilla JS (no jQuery required)
- **UI Framework**: Bootstrap 5.3
- **Icons**: Bootstrap Icons
- **Charts**: Chart.js

### Data Handling
- **Dataset**: Kaggle Credit Card Fraud Detection
- **Features**: 30 numerical features + Class label
- **Balancing**: SMOTE (Synthetic Minority Over-sampling)
- **Scaling**: StandardScaler for Time and Amount

## 🔧 Configuration

### Model Parameters
Edit `ml_train.py` to customize:
- Number of trees in Random Forest (n_estimators)
- Tree depth (max_depth)
- SMOTE parameters
- Train-test split ratio

### Flask Settings
Edit `app.py` to customize:
- Debug mode
- Port and host
- Error handling

### Styling
Edit `static/style.css` for custom colors and animations

## 📢 Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+S` | Submit prediction form |
| `Ctrl+L` | Load sample data |
| `Tab` | Navigate between elements |
| `Enter` | Activate buttons/links |

## 🐛 Troubleshooting

### Models Not Training
- Ensure dataset is at `dataset/creditcard.csv`
- Check sufficient disk space
- Verify all dependencies installed

### Predictions Show Error
- Ensure models are trained first
- Check `models/` directory has model files
- Validate all 30 features are provided

### UI Issues
- Clear browser cache (Ctrl+F5)
- Check JavaScript console for errors
- Update browser to latest version

### Performance Issues
- Larger datasets take longer to train
- SVM training uses subset for efficiency
- Consider running on machine with more RAM

## 📝 Dataset Information

**Dataset**: Credit Card Fraud Detection (Kaggle)
- **Samples**: 284,807 transactions
- **Features**: 30 (V1-V28, Time, Amount)
- **Classes**: 0 (Legitimate), 1 (Fraudulent)
- **Imbalance**: 99.8% legitimate, 0.2% fraudulent

## 🔐 Security Notes

- Models are trained locally
- No data is sent to external servers
- Predictions are made locally
- Input validation on forms

## 📚 Dependencies

```
flask>=2.0.0
numpy>=1.19.0
pandas>=1.1.0
scikit-learn>=0.24.0
imbalanced-learn>=0.8.0
joblib>=1.0.0
```

## 🚀 Future Enhancements

- [ ] Deep learning models (Neural Networks)
- [ ] Real-time API endpoint with authentication
- [ ] Database for storing predictions
- [ ] Advanced feature engineering
- [ ] Model explainability (SHAP values)
- [ ] Export predictions as PDF/CSV
- [ ] Multi-language support
- [ ] Email notifications
- [ ] User authentication
- [ ] Batch prediction upload

## 📄 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

Created as a demonstration of ML in web applications.

## 💡 Tips for Best Results

1. **Train models first** before making predictions
2. **Use realistic values** for transaction features
3. **Compare models** to understand trade-offs
4. **Monitor training logs** to understand the process
5. **Test with sample data** to get familiar with the system

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Improve documentation
- Optimize code

## ❓ FAQ

**Q: Can I train with my own dataset?**
A: Yes! Replace `dataset/creditcard.csv` with your data.

**Q: How long does training take?**
A: Typically 2-5 minutes depending on hardware.

**Q: Can I deploy this to production?**
A: Yes, use a production WSGI server like Gunicorn.

**Q: What if I get an error?**
A: Check the error message, refer to troubleshooting guide.

## 📞 Support

For issues or questions, check the troubleshooting section or review the code comments.

---

**Made with ❤️ for ML enthusiasts**
