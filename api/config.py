import pandas as pd
from pathlib import Path


class Settings:
    def __init__(self):
        self.dataset_path = Path("db/dataset_latest.csv")
        self.coordinate_dataset_path = Path("db/data_set_coordenado.csv")
        self._dataset = None
        self._coordinate_dataset = None

    @property
    def dataset(self):
        if self._dataset is None:
            self._dataset = pd.read_csv(self.dataset_path)
        return self._dataset

    @property
    def coordinate_dataset(self):
        if self._coordinate_dataset is None:
            self._coordinate_dataset = pd.read_csv(self.coordinate_dataset_path)
        return self._coordinate_dataset

    def reload_dataset(self):
        self._dataset = pd.read_csv(self.dataset_path)
        return self._dataset

    def reload_coordinate_dataset(self):
        self._coordinate_dataset = pd.read_csv(self.coordinate_dataset_path)
        return self._coordinate_dataset


settings = Settings()
