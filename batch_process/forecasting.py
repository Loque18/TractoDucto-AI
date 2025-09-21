from datetime import timedelta, datetime
from typing import List, Tuple

import pandas as pd

from weather_api_client import fetch_daily_precipitation


def extend_dataset_with_rainfall(
    df: pd.DataFrame,
    target_date: str,
    abscissa_col: str = "abscisa",
    date_col: str = "fecha",
    material_cols: Tuple[str, ...] = ("longitud", "subbase", "piedra"),
    windows: Tuple[int, ...] = (7, 15, 30),
) -> pd.DataFrame:
    out = df.copy()
    out[date_col] = pd.to_datetime(out[date_col])
    target_date_dt: datetime = pd.to_datetime(target_date)

    last_date: pd.Timestamp = out[date_col].max()
    if target_date_dt <= last_date:
        raise ValueError("target_date must be after the last record in df.")

    rainfall_api: pd.DataFrame = fetch_daily_precipitation(
        last_date + timedelta(days=1), target_date_dt
    )

    abscissas: List = out[abscissa_col].unique().tolist()
    new_rows = pd.DataFrame(
        [(abs_, d) for abs_ in abscissas for d in rainfall_api["date"]],
        columns=[abscissa_col, date_col],
    )
    new_rows = new_rows.merge(
        rainfall_api.rename(columns={"date": date_col, "rainfall": "lluvia_dia"}),
        on=date_col,
        how="left",
    )

    # fill materials with historical median
    for col in material_cols:
        if col in out.columns:
            median_val: float = float(out[col].median(skipna=True))
            new_rows[col] = median_val

    out = pd.concat([out, new_rows], ignore_index=True)

    out = out.sort_values([abscissa_col, date_col])
    for w in windows:
        out[f"lluvia_{w}d"] = (
            out.groupby(abscissa_col)["lluvia_dia"]
            .rolling(w, min_periods=1)
            .sum()
            .reset_index(level=0, drop=True)
        )

    return out.reset_index(drop=True)
