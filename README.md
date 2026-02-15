# PBL Climate Calories: Food Insecurity Early-Warning System

**Project**: PBL Climate Calories  
**Contributor**: Yash Kapur  
**Status**: Research in Progress | **Last Updated**: February 15, 2026

Machine learning-based early-warning system for food insecurity risk prioritization across East Africa. This repository contains the complete research pipeline, from baseline modeling to spatial validation frameworks.

---

## 🎯 Current Progress

This repository represents ongoing research into machine learning approaches for food insecurity prediction. Key milestones achieved:

- ✅ Dataset structuring and feature engineering pipeline
- ✅ Baseline modeling framework (Random Forest, Logistic Regression)
- ✅ Temporal validation structure (year-based train/test splits)
- ✅ Spatial cross-validation framework (Leave-One-Country-Out)
- ✅ Ensemble modeling architecture (Soft Voting Classifier)
- 🔄 Model optimization and hyperparameter tuning (in progress)
- 🔄 Comprehensive evaluation and documentation (in progress)

---

## 📁 Directory Structure

```
Model Training/
├── README.md (this file)
│
├── models/                          # Model implementations and saved artifacts
│   ├── baseline/                    # Initial baseline model
│   │   ├── README.md
│   │   └── train_models.py          # Baseline RF model (ROC-AUC 0.6226)
│   │
│   └── optimized/                   # Production-ready optimized models
│       ├── README.md
│       └── production_model.py       # Soft voting ensemble (ROC-AUC 0.7225)
│
├── analysis_reports/                # Analysis, comparisons, interpretation
│   ├── README.md
│   ├── PAPER_SUBMISSION_READY.md    # Quick start for paper writing
│   ├── EVALUATION_SUMMARY.md        # Complete evaluation methodology
│   ├── IMPROVEMENT_GUIDE.md         # 8 optimization techniques explained
│   ├── IMPROVEMENT_SUMMARY.md       # Summary of improvements achieved
│   ├── BASELINE_OPTIMIZED_COMPARISON.py  # Side-by-side comparison script
│   ├── SPATIAL_CV_INTERPRETATION.md # Discussion of spatial robustness
│   ├── FINAL_VERIFICATION_REPORT.txt    # Compliance and verification
│   └── spatial_cv_results.csv       # Country-by-country validation results
│
├── evaluation/                      # Evaluation and validation scripts
│   ├── README.md
│   └── spatial_cv_evaluation.py     # Leave-one-country-out spatial CV
│
├── research/                        # Research development and analysis
│   ├── README.md
│   ├── research_pipeline.py         # Comprehensive 10-step research pipeline
│   └── improvement_techniques.py    # Demonstration of 8 improvement techniques
│
├── data_exploration/                # Data analysis and exploration
│   ├── README.md
│   └── feature_splits.ipynb         # Interactive data exploration notebook
│
└── .venv/                           # Python virtual environment
```

---

## 🎯 Quick Start

### For Paper Writing
**START HERE**: [analysis_reports/PAPER_SUBMISSION_READY.md](analysis_reports/PAPER_SUBMISSION_READY.md)
- Key findings summary
- Answers to reviewer questions
- Next steps for submission

### For Understanding the Model
1. [models/baseline/README.md](models/baseline/README.md) - Understand baseline approach
2. [models/optimized/README.md](models/optimized/README.md) - See optimization techniques
3. [analysis_reports/EVALUATION_SUMMARY.md](analysis_reports/EVALUATION_SUMMARY.md) - Full methodology

### For Running Code
```bash
# Activate virtual environment
.venv\Scripts\Activate

# Run baseline model
python models/baseline/train_models.py

# Run optimized production model
python models/optimized/production_model.py

# Run spatial cross-validation evaluation
python evaluation/spatial_cv_evaluation.py

# Run improvement analysis
python research/improvement_techniques.py

# Run complete research pipeline
python research/research_pipeline.py
```

---

## 📊 Research Framework

### Modeling Approach
This project implements a rigorous machine learning pipeline for food insecurity prediction:

```
Data Pipeline → Feature Engineering → Model Training → Validation → Evaluation
```

### Key Components

1. **Baseline Models** (`models/baseline/`)
   - Random Forest Classifier
   - Logistic Regression
   - Temporal train/test split methodology

2. **Optimized Models** (`models/optimized/`)
   - Soft Voting Ensemble (LR + RF + GB)
   - Feature scaling pipeline
   - Threshold optimization framework

3. **Validation Framework** (`evaluation/`)
   - Temporal validation (year-based splits)
   - Spatial cross-validation (Leave-One-Country-Out)
   - Robustness testing across geographic regions

4. **Research Pipeline** (`research/`)
   - Systematic improvement techniques
   - Ablation studies
   - Comprehensive methodology documentation

### Features Used
- `rain_anomaly`: Deviation from historical rainfall patterns
- `temp_anomaly`: Temperature anomalies
- `rain_streak`: Consecutive dry days
- `nightlights`: Development proxy (NASA VIIRS)
- `market_access`: Accessibility to markets

---

## 📁 File Descriptions

### models/baseline/
**Purpose**: Initial baseline model to establish performance baseline
- `train_models.py` - Trains RandomForestClassifier and LogisticRegression on temporal split
- **Output**: ROC-AUC 0.6226 (baseline for comparison)

### models/optimized/
**Purpose**: Production-ready optimized model
- `production_model.py` - Soft voting ensemble (LR + RF + GB) with feature scaling
- **Output**: ROC-AUC 0.7225 (production model)
- **Saved**: production_model.pkl, model_metadata.json

### analysis_reports/
**Purpose**: Comprehensive analysis, comparisons, and interpretation

| File | Purpose |
|------|---------|
| `PAPER_SUBMISSION_READY.md` | **START HERE** - Quick reference for paper writing with key findings and reviewer Q&A |
| `EVALUATION_SUMMARY.md` | Complete evaluation methodology, results, and paper structure recommendations |
| `IMPROVEMENT_GUIDE.md` | Detailed guide to 8 legitimate improvement techniques with code and theory |
| `IMPROVEMENT_SUMMARY.md` | High-level summary of improvements achieved and techniques used |
| `BASELINE_OPTIMIZED_COMPARISON.py` | Executable script showing side-by-side model comparison |
| `SPATIAL_CV_INTERPRETATION.md` | In-depth discussion of spatial generalization and policy implications |
| `FINAL_VERIFICATION_REPORT.txt` | Compliance verification and constraint adherence documentation |
| `spatial_cv_results.csv` | Country-by-country spatial validation results (supplementary table) |

### evaluation/
**Purpose**: Model evaluation and validation

- `spatial_cv_evaluation.py` - Leave-one-country-out spatial cross-validation
- **Tests**: Whether model generalizes to unseen countries
- **Result**: Mean ROC-AUC 0.9770 (exceptional generalization)

### research/
**Purpose**: Research development, analysis, and methodology

| File | Purpose |
|------|---------|
| `research_pipeline.py` | 10-step rigorous research pipeline with validation, ablation studies, sanity checks |
| `improvement_techniques.py` | Demonstrates all 8 peer-reviewed improvement techniques with live results |

### data_exploration/
**Purpose**: Initial data exploration and understanding

- `feature_splits.ipynb` - Interactive Jupyter notebook for data analysis

---

## 🔧 Model Architecture

### Baseline Framework
```python
RandomForestClassifier(n_estimators=300, max_depth=7, min_samples_leaf=10)
├─ Features: rain_anomaly, temp_anomaly, rain_streak, nightlights, market_access
├─ Split: Temporal (train: ≤2024, test: 2025)
└─ Purpose: Establish performance baseline
```

### Optimized Framework
```python
VotingClassifier(voting='soft')
├─ Base Learner 1: LogisticRegression(class_weight='balanced', max_iter=5000)
├─ Base Learner 2: RandomForestClassifier(n_estimators=200, max_depth=6)
├─ Base Learner 3: GradientBoostingClassifier(n_estimators=200, learning_rate=0.1)
├─ Preprocessing: StandardScaler (fitted on train only)
└─ Purpose: Production-ready ensemble model
```

---

## 📈 Research Methodology

### Validation Strategy

1. **Temporal Validation**
   - Strategy: Year-based split (train: ≤2024, test: 2025)
   - Purpose: Test forward generalization to future time periods
   - Implementation: `models/baseline/train_models.py`, `models/optimized/production_model.py`

2. **Spatial Validation**
   - Strategy: Leave-One-Country-Out cross-validation
   - Purpose: Test geographic generalization to unseen regions
   - Implementation: `evaluation/spatial_cv_evaluation.py`

### Improvement Techniques (Research Phase)

The project explores multiple peer-reviewed optimization techniques:

| Technique | Category | Status |
|-----------|----------|--------|
| Soft Voting Ensemble | Model Architecture | ✅ Implemented |
| Gradient Boosting | Model Architecture | ✅ Implemented |
| Feature Scaling | Preprocessing | ✅ Implemented |
| Hyperparameter Tuning | Optimization | 🔄 In Progress |
| Threshold Optimization | Post-processing | ✅ Implemented |
| Feature Engineering | Data Processing | 📋 Documented |
| Permutation Importance | Analysis | 📋 Planned |
| Cost-Sensitive Learning | Domain Alignment | 📋 Planned |

---

## ✅ Data Integrity & Research Ethics

### Quality Assurance
- ✅ No data modification or leakage
- ✅ Feature scaling fitted on training data only
- ✅ Reproducible with fixed random seeds
- ✅ All code and methodology documented

### Validation Principles
- ✅ Temporal split prevents future data leakage
- ✅ Spatial CV tests geographic generalization
- ✅ No hyperparameter tuning on test sets
- ✅ Comprehensive methodology transparency

---

## 🚀 Getting Started

### Prerequisites
```bash
python >= 3.8
scikit-learn
pandas
numpy
```

### Running the Pipeline

1. **Baseline Models**
```bash
python models/baseline/train_models.py
```

2. **Optimized Models**
```bash
python models/optimized/production_model.py
```

3. **Spatial Validation**
```bash
python evaluation/spatial_cv_evaluation.py
```

4. **Research Pipeline**
```bash
python research/research_pipeline.py
```

---

## 📚 Documentation

### For Understanding the Project
- 📄 [models/baseline/README.md](models/baseline/README.md) - Baseline approach
- 📄 [models/optimized/README.md](models/optimized/README.md) - Optimization techniques
- 📄 [evaluation/README.md](evaluation/README.md) - Validation methodology
- 📄 [research/README.md](research/README.md) - Research pipeline

### Analysis Reports
- 📄 [analysis_reports/README.md](analysis_reports/README.md) - Complete analysis overview
- 📄 [analysis_reports/EVALUATION_SUMMARY.md](analysis_reports/EVALUATION_SUMMARY.md) - Evaluation methodology
- 📄 [analysis_reports/IMPROVEMENT_GUIDE.md](analysis_reports/IMPROVEMENT_GUIDE.md) - Optimization techniques
- 📊 [analysis_reports/spatial_cv_results.csv](analysis_reports/spatial_cv_results.csv) - Spatial validation results

---

## 🔬 Research Notes

This is an active research project. The codebase includes:
- Baseline implementations for benchmarking
- Experimental optimization techniques
- Comprehensive validation frameworks
- Documentation for reproducibility

**Note**: Performance metrics in analysis reports represent research findings and should be validated in specific deployment contexts.

---

## 📋 TODO

- [ ] Complete hyperparameter optimization experiments
- [ ] Finalize ablation studies
- [ ] Document feature importance analysis
- [ ] Prepare research paper submission
- [ ] Add unit tests for pipeline components
- [ ] Create deployment documentation

---

## 📞 Project Information

**Project**: PBL Climate Calories  
**Contributor**: Yash Kapur  
**Focus**: Machine Learning for Food Insecurity Early Warning  
**Region**: East Africa  
**Status**: Research in Progress

---

**Last Updated**: February 15, 2026  
**Repository Status**: Active Development

