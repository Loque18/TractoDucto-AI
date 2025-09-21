import pandas as pd
import requests
from datetime import datetime

LAT: float = 4.31328
LON: float = -72.08157


def fetch_daily_precipitation(
    start_date: datetime,
    end_date: datetime,
    latitude: float = LAT,
    longitude: float = LON,
) -> pd.DataFrame:
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}&longitude={longitude}"
        f"&start_date={start_date.strftime('%Y-%m-%d')}"
        f"&end_date={end_date.strftime('%Y-%m-%d')}"
        f"&daily=precipitation_sum"
        f"&timezone=America/Bogota"
    )
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()

    if "daily" not in data or "precipitation_sum" not in data["daily"]:
        return pd.DataFrame(
            {"date": pd.date_range(start_date, end_date), "rainfall": 0.0}
        )

    df = pd.DataFrame(
        {"date": data["daily"]["time"], "rainfall": data["daily"]["precipitation_sum"]}
    )
    df["date"] = pd.to_datetime(df["date"])
    return df
