# Baseline Model

The baseline model establishes initial performance using standard configurations.

## 📊 Model Details

**Type**: RandomForestClassifier  
**Hyperparameters**: n_estimators=300, max_depth=7, min_leaf=10  
**Data Split**: Temporal (train: year ≤ 2024, test: year == 2025)  
**Features**: 5 base features + 1 interaction term  

## 🎯 Performance

| Metric | Value |
|--------|-------|
| ROC-AUC | 0.6226 |
| Precision@Top-20% | 0.6552 |
| Recall | 0.1081 (catches 8 out of 74 high-risk) |
| True Positives | 8/74 |

## 📁 Files

- `train_models.py` - Script to train baseline model and evaluate performance

## 🚀 Running the Baseline

```bash
python train_models.py
```

## 📖 What It Does

1. Loads data (1,330 districts across 5 countries)
2. Creates temporal split (train: ≤2024, test: 2025)
3. Trains RandomForestClassifier with standard hyperparameters
4. Evaluates on test set
5. Prints confusion matrix and feature importance
6. Outputs baseline metrics for comparison

## 📌 Key Insight

Baseline model works but is **too conservative**:
- Only catches 10.8% of high-risk areas
- When recommending top 20%, accuracy is 65.5%
- Foundation for optimization (see optimized/ folder)

## ↔️ Comparison

**Baseline ROC-AUC**: 0.6226  
**Optimized ROC-AUC**: 0.7225  
**Improvement**: +16.0%

→ See [../optimized/README.md](../optimized/README.md) for improvements

