from enum import Enum
import pandas as pd
import math

from fastapi import HTTPException

from config import settings

from points.predictive_dto import ForecastPointRequest
from datetime import datetime, timedelta


class CriticidadLevel(str, Enum):
    ALTA = "ALTA"
    BAJA = "BAJA"
    MEDIA = "MEDIA"
    NULA = "NULA"
    REPARADO = "REPARADO"


class PredictiveService:
    def __init__(self, model):
        self.model = model

    def list_points_forecast(self, date: str) -> list:
        df = settings.dataset
        date_data = df[df["fecha"] == date]
        if date_data.empty:
            raise ValueError(f"date_not_found")

        points_overview = {}
        unique_points = date_data["abscisa"].unique()

        for point_id in unique_points:
            row = date_data[date_data["abscisa"] == point_id].iloc[0]

            coordinates = _get_coordinates(point_id)
            criticidad_enum = _map_criticidad_to_enum(row.get("criticidad", None))

            points_overview[point_id] = {
                "coordinates": coordinates,
                "criticidad": criticidad_enum,
            }

        return points_overview

    def retrieve_point_by_id(self, dto: ForecastPointRequest):
        start_date = datetime.strptime(dto.date, "%Y-%m-%d")
        date_range = [
            (start_date + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(7)
        ]

        coordinates = _get_coordinates(dto.point_id)
        segments = []

        df = settings.dataset

        for current_date in date_range:
            row = df[(df["abscisa"] == dto.point_id) & (df["fecha"] == current_date)]

            if not row.empty:
                row = row.iloc[0]
                variables = _context_variables_from_row(row)
                critical_enum = _map_criticidad_to_enum(row.get("criticidad", None))
                segment = {
                    "point_id": dto.point_id,
                    "date": current_date,
                    "coordinates": coordinates,
                    "variables": variables,
                    "target": {"criticidad": critical_enum},
                }
            else:
                segment = {
                    "point_id": dto.point_id,
                    "date": current_date,
                    "coordinates": coordinates,
                    "variables": None,
                    "target": None,
                }

            segments.append(segment)

        return segments


def _map_criticidad_to_enum(criticidad_value: str) -> CriticidadLevel | None:
    criticidad_mapping = {
        "Alta": CriticidadLevel.ALTA,
        "Baja": CriticidadLevel.BAJA,
        "Media": CriticidadLevel.MEDIA,
        "Nula": CriticidadLevel.NULA,
        "Reparado": CriticidadLevel.REPARADO,
    }
    return criticidad_mapping.get(criticidad_value, None)


def _context_variables_from_row(row):
    """Extract context variables from a data row."""
    field_mappings = {
        "longitud": "length_m",
        "subbase": "subbase_thickness_cm",
        "piedra": "stone_thickness_cm",
        "lluvia_dia": "rainfall_daily_mm",
        "lluvia_7d": "rainfall_7d_mm",
        "lluvia_15d": "rainfall_15d_mm",
        "lluvia_30d": "rainfall_30d_mm",
    }

    context_vars = {}
    for field, output_key in field_mappings.items():
        context_vars[output_key] = _safe_float_conversion(row.get(field))

    return context_vars


def _safe_float_conversion(value):
    """Safely convert a value to float, handling None, empty strings, and invalid float values."""
    if value is None or value == "":
        return None

    try:
        float_value = float(value)
        if math.isnan(float_value) or math.isinf(float_value):
            return None
        return float_value
    except (ValueError, TypeError):
        return None


def _get_point_data(point_id: str, date: str):
    """Retrieve and filter data for a specific point and date."""
    df = settings.dataset
    filtered_data = df[(df["abscisa"] == point_id) & (df["fecha"] == date)]

    if filtered_data.empty:
        raise HTTPException(
            status_code=404, detail=f"No data found for point {point_id} on date {date}"
        )

    return filtered_data.iloc[0]


def _get_coordinates(point_id: str):
    """Get coordinates for a specific point from coordinate dataset."""
    coord_df = settings.coordinate_dataset
    coord_row = coord_df[coord_df["abscisa"] == point_id]

    if coord_row.empty:
        return None

    row = coord_row.iloc[0]
    lat = row.get("Y", None)
    lng = row.get("X", None)

    # Check for non-JSON-compliant float values
    if lat is not None and (math.isnan(lat) or math.isinf(lat)):
        lat = None
    if lng is not None and (math.isnan(lng) or math.isinf(lng)):
        lng = None

    if lat is not None and lng is not None:
        return {"lat": lat, "lng": lng}

    return None
