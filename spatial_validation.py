"""
Spatial Cross-Validation Framework

Project: PBL Climate Calories
Contributor: Yash Kapur

This module implements Leave-One-Group-Out (LOGO) spatial cross-validation
for testing model generalization across geographic regions.

Purpose:
    Spatial validation tests whether a model trained on some regions can
    generalize to completely unseen regions. This is critical for deployment
    in new geographic areas.

Status: Research Framework - Ongoing Development
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Callable, Optional
from sklearn.base import BaseEstimator
from sklearn.metrics import roc_auc_score, precision_score, recall_score


class SpatialCrossValidator:
    """
    Leave-One-Group-Out spatial cross-validation.
    
    This validator tests model performance when trained on N-1 spatial groups
    and tested on the held-out group. This simulates deployment to new regions.
    
    Example:
        If groups are countries [A, B, C, D]:
        - Fold 1: Train on [B,C,D], test on A
        - Fold 2: Train on [A,C,D], test on B
        - Fold 3: Train on [A,B,D], test on C
        - Fold 4: Train on [A,B,C], test on D
    """
    
    def __init__(
        self,
        spatial_column: str,
        feature_columns: List[str],
        target_column: str
    ):
        """
        Initialize spatial cross-validator.
        
        Args:
            spatial_column: Column defining spatial groups (e.g., 'country', 'region')
            feature_columns: List of feature names
            target_column: Name of target variable
        """
        self.spatial_column = spatial_column
        self.feature_columns = feature_columns
        self.target_column = target_column
        self.results = []
    
    def validate(
        self,
        df: pd.DataFrame,
        model_factory: Callable[[], BaseEstimator],
        threshold: float = 0.5,
        verbose: bool = True
    ) -> pd.DataFrame:
        """
        Run spatial cross-validation.
        
        Args:
            df: Full dataset with spatial_column
            model_factory: Function that returns a fresh model instance
            threshold: Classification threshold for binary predictions
            verbose: Whether to print progress
            
        Returns:
            DataFrame with results for each spatial fold
        """
        # Get unique spatial groups
        spatial_groups = sorted(df[self.spatial_column].unique())
        
        if verbose:
            print("="*70)
            print("SPATIAL CROSS-VALIDATION")
            print("="*70)
            print(f"\nSpatial Column: {self.spatial_column}")
            print(f"Number of Groups: {len(spatial_groups)}")
            print(f"Groups: {spatial_groups}")
            print(f"\nStrategy: Leave-One-Group-Out")
            print("="*70)
        
        results = []
        
        for i, holdout_group in enumerate(spatial_groups, 1):
            if verbose:
                print(f"\n[Fold {i}/{len(spatial_groups)}] Testing on: {holdout_group}")
            
            # Create spatial split
            train_mask = df[self.spatial_column] != holdout_group
            test_mask = df[self.spatial_column] == holdout_group
            
            X_train = df[train_mask][self.feature_columns]
            X_test = df[test_mask][self.feature_columns]
            y_train = df[train_mask][self.target_column]
            y_test = df[test_mask][self.target_column]
            
            # Validate test set
            if len(X_test) == 0:
                if verbose:
                    print(f"  ⚠ Skipped: No test samples")
                continue
            
            if len(y_test.unique()) < 2:
                if verbose:
                    print(f"  ⚠ Skipped: Only one class in test set")
                continue
            
            # Train fresh model for this fold
            model = model_factory()
            model.fit(X_train, y_train)
            
            # Predict
            y_pred_proba = model.predict_proba(X_test)[:, 1]
            y_pred = (y_pred_proba >= threshold).astype(int)
            
            # Calculate metrics
            metrics = self._calculate_metrics(y_test, y_pred, y_pred_proba)
            
            # Store results
            result = {
                'spatial_group': holdout_group,
                'train_size': len(X_train),
                'test_size': len(X_test),
                'n_positive': int(y_test.sum()),
                'positive_rate': y_test.mean(),
                **metrics
            }
            results.append(result)
            
            if verbose:
                print(f"  Train: {len(X_train):4d} | Test: {len(X_test):4d} | "
                      f"ROC-AUC: {metrics['roc_auc']:.4f}")
        
        self.results = results
        results_df = pd.DataFrame(results)
        
        if verbose:
            self._print_summary(results_df)
        
        return results_df
    
    def _calculate_metrics(
        self,
        y_true: pd.Series,
        y_pred: np.ndarray,
        y_pred_proba: np.ndarray
    ) -> Dict[str, float]:
        """
        Calculate evaluation metrics.
        
        Args:
            y_true: True labels
            y_pred: Binary predictions
            y_pred_proba: Prediction probabilities
            
        Returns:
            Dictionary of metrics
        """
        metrics = {
            'roc_auc': roc_auc_score(y_true, y_pred_proba),
            'precision': precision_score(y_true, y_pred, zero_division=0),
            'recall': recall_score(y_true, y_pred, zero_division=0),
        }
        
        # Business metric: Precision at top 20%
        n_top20 = max(1, int(len(y_true) * 0.20))
        top20_indices = np.argsort(y_pred_proba)[-n_top20:]
        metrics['precision_top20'] = y_true.iloc[top20_indices].mean()
        
        return metrics
    
    def _print_summary(self, results_df: pd.DataFrame):
        """Print summary statistics."""
        print("\n" + "="*70)
        print("SUMMARY STATISTICS")
        print("="*70)
        
        print(f"\nFolds Completed: {len(results_df)}")
        print(f"\nMean Performance (±std):")
        print(f"  ROC-AUC:           {results_df['roc_auc'].mean():.4f} ±{results_df['roc_auc'].std():.4f}")
        print(f"  Precision:         {results_df['precision'].mean():.4f} ±{results_df['precision'].std():.4f}")
        print(f"  Recall:            {results_df['recall'].mean():.4f} ±{results_df['recall'].std():.4f}")
        print(f"  Precision@Top-20%: {results_df['precision_top20'].mean():.4f} ±{results_df['precision_top20'].std():.4f}")
        
        print("\n" + "="*70)
    
    def get_worst_performing_groups(self, n: int = 3) -> pd.DataFrame:
        """
        Identify spatial groups with lowest performance.
        
        Args:
            n: Number of worst groups to return
            
        Returns:
            DataFrame with worst performing groups
        """
        if not self.results:
            raise ValueError("No results available. Run validate() first.")
        
        results_df = pd.DataFrame(self.results)
        return results_df.nsmallest(n, 'roc_auc')
    
    def get_best_performing_groups(self, n: int = 3) -> pd.DataFrame:
        """
        Identify spatial groups with highest performance.
        
        Args:
            n: Number of best groups to return
            
        Returns:
            DataFrame with best performing groups
        """
        if not self.results:
            raise ValueError("No results available. Run validate() first.")
        
        results_df = pd.DataFrame(self.results)
        return results_df.nlargest(n, 'roc_auc')


def compare_temporal_vs_spatial(
    temporal_metrics: Dict[str, float],
    spatial_results: pd.DataFrame
) -> Dict[str, any]:
    """
    Compare temporal and spatial validation results.
    
    Args:
        temporal_metrics: Metrics from temporal validation
        spatial_results: Results DataFrame from spatial validation
        
    Returns:
        Dictionary with comparison statistics
    """
    comparison = {
        'temporal_roc_auc': temporal_metrics.get('roc_auc', np.nan),
        'spatial_roc_auc_mean': spatial_results['roc_auc'].mean(),
        'spatial_roc_auc_std': spatial_results['roc_auc'].std(),
        'performance_gap': temporal_metrics.get('roc_auc', np.nan) - spatial_results['roc_auc'].mean(),
        'n_spatial_folds': len(spatial_results)
    }
    
    return comparison


# Example usage
if __name__ == "__main__":
    """
    Example demonstrating spatial cross-validation structure.
    
    Note: This is a template showing the workflow.
    Actual implementation requires real data and model.
    """
    from sklearn.ensemble import RandomForestClassifier
    
    print("="*70)
    print("Spatial Cross-Validation Framework")
    print("="*70)
    print("\nPurpose:")
    print("  Test model generalization to unseen geographic regions")
    print("\nMethod:")
    print("  Leave-One-Group-Out (LOGO) cross-validation")
    print("\nUse Case:")
    print("  Evaluate if a model trained on countries A, B, C")
    print("  can accurately predict outcomes in country D")
    print("\nImplementation:")
    print("  1. Define spatial groups (e.g., countries, regions)")
    print("  2. For each group:")
    print("     - Train on all other groups")
    print("     - Test on held-out group")
    print("  3. Aggregate results across all folds")
    print("\nInterpretation:")
    print("  - High performance: Model learned generalizable patterns")
    print("  - Low performance: Model may be overfitting to specific regions")
    print("  - Performance drop from temporal: Expected due to distribution shift")
    print("="*70)
    
    # Example initialization
    validator = SpatialCrossValidator(
        spatial_column='country',
        feature_columns=['rain_anomaly', 'temp_anomaly', 'rain_streak', 
                        'nightlights', 'market_access'],
        target_column='label_high_risk'
    )
    
    print("\n✓ Validator initialized")
    print("\nNext steps:")
    print("  1. Load data with spatial grouping column")
    print("  2. Define model factory: lambda: RandomForestClassifier(...)")
    print("  3. Run validation: results = validator.validate(df, model_factory)")
    print("  4. Analyze results: validator.get_worst_performing_groups()")
    print("="*70)
