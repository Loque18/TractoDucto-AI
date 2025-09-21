
from config import settings
import pandas as pd

from prophet import Prophet

from points.predictive_dto import ForecastPointRequest
from datetime import datetime, timedelta

class PredictiveService:
    def __init__(self, model):  
        self.model = model

    def get_points_forecast(self, dto: ForecastPointRequest):

        # Forecast for 7 days
        # 1. check that input is valid
        # 2. get data for point_id from settings.dataset
        # 3. apply forecasting model (e.g., ARIMA, Prophet, etc.)

        point = dto.point_id
        date = dto.date
        _date = datetime.strptime(date, "%Y-%m-%d").date()

        # 1. filter dataset for point

        point_data = settings.dataset[settings.dataset["abscisa"] == point].copy()
        if point_data.empty:
            raise ValueError(f"point_id_not_found")

        # print(point_data)

        # 2. rain series for prophet
        rain = point_data[["fecha", "lluvia_dia"]].rename(columns={"fecha": "ds", "lluvia_dia": "y"})
        rain["ds"] = pd.to_datetime(rain["ds"])
     

        # 3. fit model
        m = Prophet(yearly_seasonality=True, weekly_seasonality=False, daily_seasonality=False)
        m.fit(rain)



        # 4. predict until selected date 
        horizon = (_date - rain["ds"].max().date()).days
        if horizon < 0:
            raise ValueError(f"date_out_of_range")
        
        future = m.make_future_dataframe(periods=horizon, freq="D")
        forecast = m.predict(future)

        print("todo ok")

        # calculate accumulated 
        forecast["lluvia_dia"] = forecast["yhat"].clip(lower=0)
        forecast["lluvia_7d"] = forecast["lluvia_dia"].rolling(7, min_periods=1).sum()
        forecast["lluvia_15d"] = forecast["lluvia_dia"].rolling(15, min_periods=1).sum()
        forecast["lluvia_30d"] = forecast["lluvia_dia"].rolling(30, min_periods=1).sum()

        # select requested date
        row = forecast[forecast["ds"].dt.date == _date].iloc[0]

        # build features for classification
        features = {
            "longitud": point_data["longitud"].iloc[0],
            "subbase": str(point_data["subbase"].iloc[0]),
            "piedra": str(point_data["piedra"].iloc[0]),
            "crudo": str(point_data["crudo"].iloc[0]),
            "abscisa_m": point_data["station_m"].iloc[0],
            "lluvia_dia": row["lluvia_dia"],
            "lluvia_7d": row["lluvia_7d"],
            "lluvia_15d": row["lluvia_15d"],
            "lluvia_30d": row["lluvia_30d"],
        }

        # features for classification
        print("todo sigue ok")

        X = pd.DataFrame([features])
        output_pred = self.model.predict(X)[0]
        
        return {
            "punto": {
                "coordinates": {
                    "lat": point_data["Y"].iloc[0],
                    "lng": point_data["X"].iloc[0]
                },
                "criticidad": output_pred
            },
        }