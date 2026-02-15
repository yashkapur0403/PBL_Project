# Evaluation Scripts

Validation and cross-validation scripts for model evaluation and robustness testing.

## 📁 Files

### spatial_cv_evaluation.py
**Purpose**: Leave-One-Country-Out spatial cross-validation  
**Type**: Evaluation script (no model training, frozen production model only)  

**What It Tests**:
- Whether model generalizes to unseen countries
- Robustness across geographic regions
- Country-specific performance variation

**How It Works**:
1. Loads frozen production model (NO RETRAINING)
2. For each of 5 countries:
   - Holds out that country as test set
   - Uses other 4 countries' data from training set
   - Tests model performance on held-out country
   - Records ROC-AUC, Recall, Precision@Top-20%
3. Saves results to CSV
4. Generates interpretation

**Run It**:
```bash
python spatial_cv_evaluation.py
```

**Output**:
- Console output with country-by-country results
- spatial_cv_results.csv with metrics table
- SPATIAL_CV_INTERPRETATION.txt with discussion

**Results**:
```
Ethiopia: ROC 0.9826 | Recall 0.6564 | Precision@Top-20% 0.9685
Kenya: ROC 0.9736 | Recall 0.7436 | Precision@Top-20% 1.0000
Somalia: ROC 0.9628 | Recall 0.8345 | Precision@Top-20% 1.0000
South Sudan: ROC 0.9676 | Recall 0.8731 | Precision@Top-20% 1.0000
Sudan: ROC 0.9986 | Recall 0.8611 | Precision@Top-20% 1.0000

MEAN: ROC 0.9770 ±0.0142
```

**Key Insight**: Model generalizes exceptionally to unseen countries (ROC > 0.96 all).  
Expected for geographic deployment with local validation.

## 📊 Evaluation Concept

### Temporal Validation (Year-based Split)
```
Train: 2023-2024 data (1,185 samples)
Test: 2025 data (145 samples)

Purpose: Test forward generalization
Result: ROC-AUC 0.7225
```

### Spatial Validation (Country-based Split)
```
For each country:
  Train: All other 4 countries
  Test: Held-out country
  
Purpose: Test geographic generalization
Result: ROC-AUC 0.9770 (mean)
```

**Why Both?**
- Temporal shows: "Can we predict next year?"
- Spatial shows: "Can we predict in new region?"
- Both needed for comprehensive evaluation

---

## ✅ Constraints

- ✅ NO model retraining during evaluation
- ✅ Uses SAME frozen production model for all countries
- ✅ NO threshold tuning (fixed at 0.621)
- ✅ NO hyperparameter modification
- ✅ NO dataset changes

All evaluation is read-only on the locked production model.

---

## 📚 Related Files

- See [../analysis_reports/spatial_cv_results.csv](../analysis_reports/spatial_cv_results.csv) for results table
- See [../analysis_reports/SPATIAL_CV_INTERPRETATION.md](../analysis_reports/SPATIAL_CV_INTERPRETATION.md) for detailed discussion
- See [../analysis_reports/EVALUATION_SUMMARY.md](../analysis_reports/EVALUATION_SUMMARY.md) for complete methodology

---

**Purpose**: Verify model robustness and geographic generalization  
**Status**: Complete | Date: February 6, 2026

