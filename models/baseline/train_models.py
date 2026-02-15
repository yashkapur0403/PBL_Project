"""
Train and evaluate machine learning models for high-risk classification.
Uses temporal split (train: year <= 2024, test: year == 2025).

Project: PBL Climate Calories
Contributor: Yash Kapur
"""

import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
)

# Define features and target
FEATURE_COLUMNS = ['rain_anomaly', 'temp_anomaly', 'rain_streak', 'nightlights', 'market_access']
TARGET_COLUMN = 'label_high_risk'

# Data path
DATA_PATH = r'C:\Users\HP\OneDrive\Desktop\PBL ML\fresh_pipeline\data\processed\final_ml_dataset.parquet'


def load_data(filepath):
    """
    Load dataset from parquet file.
    
    Args:
        filepath: Path to parquet file
        
    Returns:
        DataFrame with the dataset
    """
    df = pd.read_parquet(filepath)
    return df


def create_temporal_split(df):
    """
    Create temporal train-test split (no random shuffle).
    Train: year <= 2024
    Test: year == 2025
    
    Args:
        df: Input dataframe
        
    Returns:
        Tuple of (X_train, X_test, y_train, y_test)
    """
    # Create masks for temporal split
    train_mask = df['year'] <= 2024
    test_mask = df['year'] == 2025
    
    # Extract features and target
    X_train = df[train_mask][FEATURE_COLUMNS].copy()
    X_test = df[test_mask][FEATURE_COLUMNS].copy()
    y_train = df[train_mask][TARGET_COLUMN].copy()
    y_test = df[test_mask][TARGET_COLUMN].copy()
    
    return X_train, X_test, y_train, y_test


def print_metrics(model_name, y_true, y_pred, y_pred_proba=None):
    """
    Print comprehensive evaluation metrics.
    
    Args:
        model_name: Name of the model
        y_true: True labels
        y_pred: Predicted labels
        y_pred_proba: Predicted probabilities (for ROC-AUC)
    """
    accuracy = accuracy_score(y_true, y_pred)
    precision = precision_score(y_true, y_pred, zero_division=0)
    recall = recall_score(y_true, y_pred, zero_division=0)
    f1 = f1_score(y_true, y_pred, zero_division=0)
    cm = confusion_matrix(y_true, y_pred)
    
    print("\n" + "="*70)
    print(f"{model_name} - EVALUATION METRICS")
    print("="*70)
    print(f"Accuracy:       {accuracy:.4f}")
    print(f"Precision:      {precision:.4f}")
    print(f"Recall:         {recall:.4f}")
    print(f"F1-Score:       {f1:.4f}")
    
    # ROC-AUC (if probabilities available)
    if y_pred_proba is not None:
        roc_auc = roc_auc_score(y_true, y_pred_proba)
        print(f"ROC-AUC:        {roc_auc:.4f}")
    
    # Confusion Matrix
    print("\nConfusion Matrix:")
    print(cm)
    print(f"  TN: {cm[0, 0]}, FP: {cm[0, 1]}")
    print(f"  FN: {cm[1, 0]}, TP: {cm[1, 1]}")


def main():
    """Main training pipeline."""
    
    print("\n" + "="*70)
    print("MACHINE LEARNING MODEL TRAINING")
    print("="*70)
    
    # Load data
    print("\n[1/5] Loading data...")
    df = load_data(DATA_PATH)
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    # Create temporal split
    print("\n[2/5] Creating temporal split (NO random shuffle)...")
    X_train, X_test, y_train, y_test = create_temporal_split(df)
    print(f"Train set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")
    print(f"Train class distribution: {np.bincount(y_train)}")
    print(f"Test class distribution: {np.bincount(y_test)}")
    
    # Model 1: Logistic Regression (Baseline)
    print("\n[3/5] Training Logistic Regression (Baseline)...")
    lr_model = LogisticRegression(random_state=42, max_iter=1000)
    lr_model.fit(X_train, y_train)
    y_pred_lr = lr_model.predict(X_test)
    y_pred_proba_lr = lr_model.predict_proba(X_test)[:, 1]
    
    print_metrics(
        "Logistic Regression",
        y_test,
        y_pred_lr,
        y_pred_proba_lr
    )
    
    # Model 2: Random Forest Classifier
    print("\n[4/5] Training Random Forest Classifier...")
    rf_model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )
    rf_model.fit(X_train, y_train)
    y_pred_rf = rf_model.predict(X_test)
    y_pred_proba_rf = rf_model.predict_proba(X_test)[:, 1]
    
    print_metrics(
        "Random Forest",
        y_test,
        y_pred_rf,
        y_pred_proba_rf
    )
    
    # Feature importance (Random Forest)
    print("\n[5/5] Feature Importance (Random Forest)...")
    feature_importance = pd.DataFrame({
        'Feature': FEATURE_COLUMNS,
        'Importance': rf_model.feature_importances_
    }).sort_values('Importance', ascending=False)
    
    print("\n" + "="*70)
    print("Feature Importance:")
    print("="*70)
    for idx, row in feature_importance.iterrows():
        print(f"{row['Feature']:20s} {row['Importance']:.4f}")
    
    # Final summary
    print("\n" + "="*70)
    print("TRAINING COMPLETE")
    print("="*70)
    print("✓ Data loaded without modification")
    print("✓ Temporal split applied (no data leakage)")
    print("✓ Models trained and evaluated")
    print("="*70)


if __name__ == "__main__":
    main()
