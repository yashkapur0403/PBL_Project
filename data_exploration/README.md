# Data Exploration

Initial data exploration and understanding of dataset characteristics.

## 📁 Files

### feature_splits.ipynb
**Purpose**: Interactive exploration of data and features  
**Type**: Jupyter Notebook  
**Format**: .ipynb (Interactive Python notebook)

**What You Can Do**:
- Run exploratory analysis interactively
- Visualize distributions and relationships
- Test ideas quickly without writing scripts
- Document findings alongside code

**To Open/Run**:
```bash
# Activate environment
.venv\Scripts\Activate

# Open in Jupyter
jupyter notebook feature_splits.ipynb

# Or in VS Code
# Right-click → Open with → Jupyter
```

**Typical Contents** (Exploratory):
- Data shape and overview
- Null value checks
- Feature distributions
- Correlation analysis
- Class balance exploration
- Geographic distribution
- Temporal patterns
- Feature relationships

---

## 🔍 Dataset Overview

**Dataset**: final_ml_dataset.parquet  
**Rows**: 1,330 districts  
**Columns**: 11 (features + metadata)  
**Countries**: 5 (Ethiopia, Kenya, Somalia, South Sudan, Sudan)  
**Time Period**: 2020-2025  

**Features**:
1. rain_anomaly - Rainfall deviation
2. temp_anomaly - Temperature deviation
3. rain_streak - Consecutive dry days
4. nightlights - Development proxy
5. market_access - Market connectivity
6. target: label_high_risk - Binary classification

---

## 📊 Key Dataset Facts

- **No Missing Values**: All 1,330 rows complete
- **No Duplicates**: All rows unique
- **Class Balance**: 40% high-risk, 60% low-risk
- **Temporal**: Data spans 2020-2025 annually
- **Geographic**: 5 countries with varying sample sizes

---

## 🎯 Purpose

This folder enables:
- Quick data understanding before modeling
- Visual exploration of patterns
- Hypothesis testing on data
- Documentation of insights
- Interactive analysis with colleagues

---

## 📚 Relationship to Other Folders

- **Outputs of this exploration** feed into [../research/](../research/)
- **Insights inform** feature engineering in [../models/](../models/)
- **Data understanding** ensures [../evaluation/](../evaluation/) validity

---

**Purpose**: Initial exploratory data analysis  
**Status**: Available for interactive exploration  
**Date**: February 6, 2026

