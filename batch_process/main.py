import argparse
import re
from typing import List
from pathlib import Path

import pandas as pd
import joblib

from forecasting import extend_dataset_with_rainfall


def to_str_func(Z):
    return Z.astype(str)


xgb_model = joblib.load("models/xgb_model.pkl")

# Criticality mapping from model predictions to labels
CRITICITY_MAP = {
    0: "Nula",
    1: "Baja",
    2: "Media",
    3: "Alta",
    4: "Reparado"
}

def get_criticity(features: pd.DataFrame) -> pd.Series:

    model_features = features.copy()

    model_features = model_features.fillna(0)

    predictions = xgb_model.predict(model_features)

    return pd.Series(predictions, index=features.index)



def abscisa_to_meters(x: str) -> int | None:
    try:
        match = re.match(r"(\d+)\+(\d+)", str(x))
        if match:
            km = int(match.group(1))
            m = int(match.group(2))
            return km * 1000 + m
        else:
            return None
    except Exception:
        return None


def generate_predictions(df: pd.DataFrame, target_date: str) -> pd.DataFrame:
    df_ext: pd.DataFrame = extend_dataset_with_rainfall(df, target_date)

    if "abscisa_m" not in df_ext.columns and "abscisa" in df_ext.columns:
        df_ext["abscisa_m"] = df_ext["abscisa"].apply(abscisa_to_meters)

    if "crudo" not in df_ext.columns:
        df_ext["crudo"] = "SinRegistro"

    if "lluvia30_pred" not in df_ext.columns and "lluvia_30d" in df_ext.columns:
        df_ext["lluvia30_pred"] = df_ext["lluvia_30d"]

    features = df_ext.copy()

    print(features.columns)
    
    df_ext["criticidad_code"] = get_criticity(features)
    df_ext["criticidad"] = df_ext["criticidad_code"].map(CRITICITY_MAP)

    return df_ext


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate criticity predictions.")
    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument("--output", required=True, help="Path to save output CSV file")
    parser.add_argument("--date", required=True, help="Target date (YYYY-MM-DD)")

    args = parser.parse_args()

    df = pd.read_csv(args.input)

    df_out = generate_predictions(df, args.date)

    df_out.to_csv(args.output, index=False)
    print(f"✅ Predictions saved to {args.output}")


if __name__ == "__main__":
    main()
