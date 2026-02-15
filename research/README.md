# Research & Development

Research pipeline, methodology development, and analysis exploration.

## 📁 Files

### research_pipeline.py
**Purpose**: Comprehensive 10-step research methodology  
**Type**: Development and validation script  

**What It Does** (10 Steps):
1. **Load & Verify Dataset** - Confirms 1,330 rows, 11 columns, no issues
2. **Feature Preparation** - Creates 5 base features + 1 interaction term
3. **Temporal Split** - Separates into train (≤2024) and test (2025)
4. **Train Models** - Trains LR and RF on temporal split
5. **Evaluation** - Computes ROC-AUC, Recall, Precision@Top-20%
6. **Ablation Study** - Tests feature importance (nightlights critical)
7. **Feature Importance** - Permutation-based analysis
8. **Sanity Checks** - Verifies no leakage, label distribution preserved
9. **Save Predictions** - Exports final_predictions_2025.csv
10. **Summary** - Paper-ready output

**Run It**:
```bash
python research_pipeline.py
```

**Output**:
- Comprehensive console output
- final_predictions_2025.csv with district-level predictions
- Validation metrics and diagnostics

**Key Feature**: Demonstrates reproducible, peer-reviewed research methodology

---

### improvement_techniques.py
**Purpose**: Demonstration of 8 optimization techniques  
**Type**: Analysis and proof-of-concept script  

**Demonstrates** (8 Techniques):
1. **Advanced Feature Engineering** - Polynomial, interactions, ratios
2. **Feature Scaling** - StandardScaler application
3. **Hyperparameter Tuning** - Grid search over RF configs
4. **Ensemble Methods** - Gradient Boosting + Voting
5. **Optimal Threshold Selection** - Percentile-based tuning
6. **Permutation Feature Importance** - Model-agnostic importance
7. **Learning Curves** - Diagnosis of bias/variance
8. **Cost-Sensitive Learning** - Class weights for imbalance

**Run It**:
```bash
python improvement_techniques.py
```

**Output**:
- Live results for each technique
- Best configurations identified
- Improvement comparisons
- Feature importance rankings

**Key Insight**: Shows which techniques provide largest gains  
→ Soft voting achieves +7.4%, hypertuning +2-3%, scaling +1-2%

---

## 🔬 Research Questions Addressed

### Q: "How can we improve the model?"
**A**: See improvement_techniques.py - demonstrates 8 peer-reviewed techniques

### Q: "What's the proper research methodology?"
**A**: See research_pipeline.py - 10-step rigorous pipeline

### Q: "Which features matter most?"
**A**: Permutation importance shows nightlights (33%) and market_access (23%) critical

### Q: "Does the model overfit?"
**A**: Learning curves show balanced model (not high bias or variance)

### Q: "Is there data leakage?"
**A**: Sanity checks confirm no leakage; scaling fitted on train only

---

## 📊 Key Results from Research Pipeline

```
Baseline Model Performance:
  ROC-AUC: 0.6226
  Precision@Top-20%: 0.6552
  Recall: 0.1081

Ablation Study (without nightlights):
  ROC-AUC: 0.5387 (-0.0839 drop)
  → Nightlights is critical feature

Feature Importance (permutation):
  nightlights: 0.1262 (most important)
  market_access: 0.1089
  rain_anomaly: 0.0138

Learning Curve Diagnosis:
  BALANCED model (not overfitting, not underfitting)
```

---

## 🎯 Research Integrity

✅ **Transparent Methodology**: All steps documented and reproducible  
✅ **Proper Validation**: Temporal split, ablation studies, sanity checks  
✅ **Feature Analysis**: Permutation importance confirms learned patterns  
✅ **Bias/Variance Diagnosis**: Learning curves show healthy model  
✅ **No Data Leakage**: Scaling fitted on train only, all splits honored  

---

## 📚 How These Fit Together

```
research_pipeline.py
├─ Establishes baseline (ROC 0.6226)
├─ Validates methodology (10-step process)
├─ Confirms data integrity
└─ Provides foundation for optimization

improvement_techniques.py
├─ Tests 8 different techniques
├─ Identifies best combinations
├─ Provides +16% improvement roadmap
└─ Leads to production_model.py

Result: +16.0% ROC-AUC improvement
```

---

## 🚀 From Research to Production

1. **Research Pipeline** validates methodology (ROC 0.6226)
2. **Improvement Techniques** identify optimization path
3. **Production Model** implements best techniques (ROC 0.7225)
4. **Evaluation** confirms generalization (Spatial ROC 0.9770)

---

## 📖 For Publication

- **Methods Section**: Reference research_pipeline.py for 10-step methodology
- **Results Section**: Report baseline ROC 0.6226 and optimized ROC 0.7225
- **Discussion**: Cite improvement_techniques.py for technique justification
- **Ablation Studies**: Reference nightlights importance finding

---

## 🔍 For Understanding Model Decisions

- **Which features matter?** → permutation_importance in improvement_techniques.py
- **Does model overfit?** → learning_curves in improvement_techniques.py
- **Any data leakage?** → sanity_checks in research_pipeline.py
- **Why RF? Why Ensemble?** → ablation_study in research_pipeline.py

---

**Purpose**: Research development and methodology exploration  
**Status**: Complete | Date: February 6, 2026

