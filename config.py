# Configuration file for Fraud Detection System

import os

# Flask Configuration
DEBUG = True
HOST = "localhost"
PORT = 5000

# Dataset Configuration
DATASET_PATH = "dataset/creditcard.csv"
TEST_SIZE = 0.2
RANDOM_STATE = 42

# Model Configuration
MODELS_DIR = "models"

# Logistic Regression
LR_MAX_ITER = 1000
LR_RANDOM_STATE = 42

# Random Forest
RF_N_ESTIMATORS = 50
RF_MAX_DEPTH = 10
RF_N_JOBS = -1
RF_RANDOM_STATE = 42

# SVM
SVM_KERNEL = "rbf"
SVM_TRAIN_SUBSET = 8000
SVM_TEST_SUBSET = 2000
SVM_RANDOM_STATE = 42

# LightGBM
LGBM_N_ESTIMATORS = 100
LGBM_NUM_LEAVES = 31
LGBM_LEARNING_RATE = 0.1
LGBM_RANDOM_STATE = 42
LGBM_N_JOBS = -1

# SMOTE Configuration
SMOTE_RANDOM_STATE = 42

# Scaling Configuration
SCALE_FEATURES = ['Time', 'Amount']

# UI Configuration
BOOTSTRAP_VERSION = "5.3.0"
BOOTSTRAP_ICONS_VERSION = "1.10.0"
CHARTJS_VERSION = "4.4.0"

# Feature Configuration
NUM_FEATURES = 30  # Total transaction features
