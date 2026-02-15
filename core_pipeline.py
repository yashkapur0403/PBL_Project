"""
Core ML Pipeline for Food Insecurity Prediction

Project: PBL Climate Calories
Contributor: Yash Kapur

This module provides a clean, modular structure for the machine learning pipeline.
It demonstrates the architecture without hardcoding specific results.

Status: Research Framework - Ongoing Development
"""

import pandas as pd
import numpy as np
from typing import Tuple, Dict, Any, Optional
from sklearn.base import BaseEstimator
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, precision_score, recall_score


class FoodInsecurityPipeline:
    """
    Modular pipeline for food insecurity prediction.
    
    This class encapsulates the complete workflow from data loading
    to model evaluation, with clear separation of concerns.
    
    Attributes:
        feature_columns (list): Names of feature columns to use
        target_column (str): Name of target variable
        temporal_column (str): Column used for temporal splits
        spatial_column (str): Column used for spatial validation
    """
    
    def __init__(
        self,
        feature_columns: list,
        target_column: str = 'label_high_risk',
        temporal_column: str = 'year',
        spatial_column: Optional[str] = None
    ):
        """
        Initialize the pipeline with configuration.
        
        Args:
            feature_columns: List of feature names to use for modeling
            target_column: Name of the binary target variable
            temporal_column: Column for temporal train/test splits
            spatial_column: Column for spatial cross-validation (e.g., 'country')
        """
        self.feature_columns = feature_columns
        self.target_column = target_column
        self.temporal_column = temporal_column
        self.spatial_column = spatial_column
        self.model = None
        self.metadata = {}
    
    def load_data(self, filepath: str) -> pd.DataFrame:
        """
        Load dataset from file.
        
        Args:
            filepath: Path to data file (supports .parquet, .csv)
            
        Returns:
            DataFrame with loaded data
        """
        if filepath.endswith('.parquet'):
            df = pd.read_parquet(filepath)
        elif filepath.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            raise ValueError(f"Unsupported file format: {filepath}")
        
        # Validate required columns
        required_cols = self.feature_columns + [self.target_column, self.temporal_column]
        missing_cols = set(required_cols) - set(df.columns)
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        return df
    
    def create_temporal_split(
        self,
        df: pd.DataFrame,
        train_cutoff: int
    ) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
        """
        Create temporal train/test split based on time cutoff.
        
        This ensures no future data leaks into training.
        
        Args:
            df: Input dataframe
            train_cutoff: Maximum value of temporal_column for training
                         (e.g., year <= 2024 for training)
        
        Returns:
            Tuple of (X_train, X_test, y_train, y_test)
        """
        train_mask = df[self.temporal_column] <= train_cutoff
        test_mask = df[self.temporal_column] > train_cutoff
        
        X_train = df[train_mask][self.feature_columns].copy()
        X_test = df[test_mask][self.feature_columns].copy()
        y_train = df[train_mask][self.target_column].copy()
        y_test = df[test_mask][self.target_column].copy()
        
        return X_train, X_test, y_train, y_test
    
    def train_model(
        self,
        X_train: pd.DataFrame,
        y_train: pd.Series,
        model: BaseEstimator
    ) -> BaseEstimator:
        """
        Train a scikit-learn compatible model.
        
        Args:
            X_train: Training features
            y_train: Training labels
            model: Initialized scikit-learn model
            
        Returns:
            Fitted model
        """
        model.fit(X_train, y_train)
        self.model = model
        return model
    
    def evaluate_model(
        self,
        X_test: pd.DataFrame,
        y_test: pd.Series,
        threshold: float = 0.5
    ) -> Dict[str, float]:
        """
        Evaluate model performance on test set.
        
        Args:
            X_test: Test features
            y_test: Test labels
            threshold: Classification threshold for binary predictions
            
        Returns:
            Dictionary of evaluation metrics
        """
        if self.model is None:
            raise ValueError("Model not trained. Call train_model() first.")
        
        # Get predictions
        y_pred_proba = self.model.predict_proba(X_test)[:, 1]
        y_pred = (y_pred_proba >= threshold).astype(int)
        
        # Calculate metrics
        metrics = {
            'roc_auc': roc_auc_score(y_test, y_pred_proba),
            'precision': precision_score(y_test, y_pred, zero_division=0),
            'recall': recall_score(y_test, y_pred, zero_division=0),
        }
        
        # Business metric: Precision at top 20%
        n_top20 = max(1, int(len(y_test) * 0.20))
        top20_indices = np.argsort(y_pred_proba)[-n_top20:]
        metrics['precision_top20'] = y_test.iloc[top20_indices].mean()
        
        return metrics
    
    def spatial_cross_validation(
        self,
        df: pd.DataFrame,
        model_factory: callable
    ) -> pd.DataFrame:
        """
        Perform Leave-One-Group-Out spatial cross-validation.
        
        Tests model generalization to unseen geographic regions.
        
        Args:
            df: Full dataset with spatial_column
            model_factory: Function that returns a new model instance
            
        Returns:
            DataFrame with results for each spatial group
        """
        if self.spatial_column is None:
            raise ValueError("spatial_column not specified in pipeline config")
        
        if self.spatial_column not in df.columns:
            raise ValueError(f"Column '{self.spatial_column}' not found in data")
        
        spatial_groups = df[self.spatial_column].unique()
        results = []
        
        for group in spatial_groups:
            # Create train/test split
            train_mask = df[self.spatial_column] != group
            test_mask = df[self.spatial_column] == group
            
            X_train = df[train_mask][self.feature_columns]
            X_test = df[test_mask][self.feature_columns]
            y_train = df[train_mask][self.target_column]
            y_test = df[test_mask][self.target_column]
            
            # Skip if test set is empty or has only one class
            if len(X_test) == 0 or len(y_test.unique()) < 2:
                continue
            
            # Train fresh model for this fold
            model = model_factory()
            model.fit(X_train, y_train)
            
            # Evaluate
            y_pred_proba = model.predict_proba(X_test)[:, 1]
            
            result = {
                'spatial_group': group,
                'test_size': len(X_test),
                'n_positive': int(y_test.sum()),
                'roc_auc': roc_auc_score(y_test, y_pred_proba)
            }
            results.append(result)
        
        return pd.DataFrame(results)
    
    def get_feature_importance(self) -> pd.DataFrame:
        """
        Extract feature importance from trained model.
        
        Returns:
            DataFrame with features and their importance scores
            
        Note:
            Only works with models that have feature_importances_ attribute
        """
        if self.model is None:
            raise ValueError("Model not trained")
        
        if not hasattr(self.model, 'feature_importances_'):
            raise ValueError("Model does not support feature importance")
        
        importance_df = pd.DataFrame({
            'feature': self.feature_columns,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        return importance_df


# Example usage (for documentation purposes)
if __name__ == "__main__":
    """
    Example workflow demonstrating the pipeline structure.
    
    Note: This is a template. Actual data paths and parameters
    should be configured for your specific use case.
    """
    
    # Define features
    FEATURES = [
        'rain_anomaly',
        'temp_anomaly', 
        'rain_streak',
        'nightlights',
        'market_access'
    ]
    
    # Initialize pipeline
    pipeline = FoodInsecurityPipeline(
        feature_columns=FEATURES,
        target_column='label_high_risk',
        temporal_column='year',
        spatial_column='country'
    )
    
    print("="*70)
    print("Food Insecurity Prediction Pipeline")
    print("="*70)
    print(f"\nFeatures: {len(FEATURES)}")
    print(f"  {', '.join(FEATURES)}")
    print("\nPipeline initialized and ready for data loading.")
    print("\nNext steps:")
    print("  1. Load data: df = pipeline.load_data('path/to/data.parquet')")
    print("  2. Create split: X_train, X_test, y_train, y_test = pipeline.create_temporal_split(df, 2024)")
    print("  3. Train model: pipeline.train_model(X_train, y_train, model)")
    print("  4. Evaluate: metrics = pipeline.evaluate_model(X_test, y_test)")
    print("="*70)
