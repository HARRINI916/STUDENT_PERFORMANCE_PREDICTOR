from __future__ import annotations

import pandas as pd


class DatasetLoader:
    """Loads tabular student data from a CSV file."""

    def __init__(self, filepath: str) -> None:
        self._filepath = filepath

    def load_data(self) -> pd.DataFrame:
        return pd.read_csv(self._filepath)
