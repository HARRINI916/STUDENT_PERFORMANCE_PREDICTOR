from __future__ import annotations

from typing import Tuple

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.pipeline import Pipeline


class PerformanceModel:
    """Train/evaluate/predict wrapper around a RandomForest regressor pipeline."""

    def __init__(self, transformer) -> None:
        self._pipeline = Pipeline(
            steps=[
                ("transformer", transformer),
                (
                    "regressor",
                    RandomForestRegressor(
                        n_estimators=300,
                        random_state=42,
                        max_depth=10,
                        min_samples_leaf=2,
                    ),
                ),
            ]
        )

    def train(self, X_train: pd.DataFrame, y_train: pd.Series) -> None:
        self._pipeline.fit(X_train, y_train)

    def predict(self, feature_row: pd.DataFrame) -> float:
        return float(self._pipeline.predict(feature_row)[0])

    def evaluate(self, X_test: pd.DataFrame, y_test: pd.Series) -> Tuple[float, float]:
        predictions = self._pipeline.predict(X_test)
        mae = mean_absolute_error(y_test, predictions)
        r2 = r2_score(y_test, predictions)
        return float(mae), float(r2)
