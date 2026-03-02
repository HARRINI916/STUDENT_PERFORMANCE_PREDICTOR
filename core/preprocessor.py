from __future__ import annotations

from typing import List, Tuple

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OrdinalEncoder


class Preprocessor:
    """Handles feature/target split, train-test split, and categorical encoding setup."""

    TARGET_COLUMN = "final_performance_score"

    PARTICIPATION_MAP = {"Low": 1, "Medium": 2, "High": 3}

    CATEGORICAL_COLUMNS = [
        "department",
        "student_mood",
        "internship_completed",
    ]

    NUMERICAL_COLUMNS = [
        "year",
        "sgpa",
        "cgpa",
        "study_hours_per_day",
        "portal_level_completion",
        "attendance_percentage",
        "assignment_mark_out_of_5",
        "extra_curricular_score",
        "participation_score",
    ]

    def split_data(
        self, data: pd.DataFrame, test_size: float = 0.2, random_state: int = 42
    ) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
        data = data.copy()
        data["participation_score"] = (
            data["participation_in_class"].map(self.PARTICIPATION_MAP).fillna(2).astype(int)
        )
        X = data[self.CATEGORICAL_COLUMNS + self.NUMERICAL_COLUMNS]
        y = data[self.TARGET_COLUMN]
        return train_test_split(X, y, test_size=test_size, random_state=random_state)

    def build_transformer(self) -> ColumnTransformer:
        return ColumnTransformer(
            transformers=[
                (
                    "categorical",
                    OrdinalEncoder(
                        handle_unknown="use_encoded_value",
                        unknown_value=-1,
                    ),
                    self.CATEGORICAL_COLUMNS,
                ),
                ("numerical", "passthrough", self.NUMERICAL_COLUMNS),
            ]
        )

    def feature_columns(self) -> List[str]:
        return self.CATEGORICAL_COLUMNS + self.NUMERICAL_COLUMNS
