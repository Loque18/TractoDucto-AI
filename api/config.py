import pandas as pd
from pathlib import Path


class Settings:
    def __init__(self):
        self.dataset_path = Path("db/dataset_final.csv")
        self._dataset = None

    @property
    def dataset(self):
        if self._dataset is None:
            self._dataset = pd.read_csv(self.dataset_path)
        return self._dataset

    def reload_dataset(self):
        self._dataset = pd.read_csv(self.dataset_path)
        return self._dataset


settings = Settings()
