from fastapi import APIRouter, HTTPException
from config import settings
import math
from datetime import datetime, timedelta
from enum import Enum

router = APIRouter(tags=["Descriptive"], prefix="/points")


class CriticidadLevel(str, Enum):
    ALTA = "ALTA"
    BAJA = "BAJA"
    MEDIA = "MEDIA"
    NULA = "NULA"
    REPARADO = "REPARADO"


@router.get("/descriptive")
def get_points_overview(date: str):
    """Get overview of all points with coordinates and criticidad for a specific date."""
    try:
        df = settings.dataset

        # Get data for the specified date
        date_data = df[df["fecha"] == date]

        if date_data.empty:
            raise HTTPException(
                status_code=404, detail=f"No data found for date {date}"
            )

        points_overview = {}

        # Get unique point IDs for this date
        unique_points = date_data["abscisa"].unique()

        for point_id in unique_points:
            # Get point data for this date
            point_data = date_data[date_data["abscisa"] == point_id].iloc[0]

            # Get coordinates for this point
            coordinates = _get_coordinates(point_id)

            # Get criticidad and map to enum
            criticidad_enum = _map_criticidad_to_enum(
                point_data.get("criticidad", None)
            )

            points_overview[point_id] = {
                "coordinates": coordinates,
                "criticidad": criticidad_enum,
            }

        return points_overview

    except Exception as e:
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(
            status_code=500, detail=f"Error processing overview data: {str(e)}"
        )


@router.get("/{point_id}/descriptive")
def get_point_descriptive(point_id: str, date: str):
    try:
        # Generate 7-day date range starting from input date
        start_date = datetime.strptime(date, "%Y-%m-%d")
        date_range = [
            (start_date + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(7)
        ]

        # Get coordinates for the point (same for all days)
        coordinates = _get_coordinates(point_id)

        segments = []

        for current_date in date_range:
            try:
                # Try to get data for this specific date and point
                row = _get_point_data(point_id, current_date)

                variables = _context_variables_from_row(row)

                criticidad_enum = _map_criticidad_to_enum(row.get("criticidad", None))

                segment = {
                    "segment_id": point_id,
                    "date": current_date,
                    "coordinates": coordinates if coordinates else None,
                    "variables": variables,
                    "target": {"criticidad": criticidad_enum},
                }

            except HTTPException:
                # No data for this date, create segment with null values
                segment = {
                    "segment_id": point_id,
                    "date": current_date,
                    "coordinates": [coordinates, coordinates] if coordinates else None,
                    "variables": None,
                    "target": None,
                }

            segments.append(segment)

        return segments

    except Exception as e:
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=500, detail=f"Error processing data: {str(e)}")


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


def _format_descriptive_data(row):
    """Format row data into descriptive statistics and clean raw data."""
    numerical_columns = [
        "longitud",
        "subbase",
        "piedra",
        "crudo",
        "lluvia_dia",
        "lluvia_7d",
        "lluvia_15d",
        "lluvia_30d",
        "criticidad_code",
    ]

    descriptive_stats = {}
    for col in numerical_columns:
        if col in row and row[col] is not None:
            value = float(row[col]) if row[col] != "" else None
            # Check for non-JSON-compliant float values
            if value is not None and (math.isnan(value) or math.isinf(value)):
                value = None
            descriptive_stats[col] = {"value": value, "type": "numerical"}

    # Clean raw_data for JSON serialization
    raw_data = {}
    for key, value in row.to_dict().items():
        if isinstance(value, float) and (math.isnan(value) or math.isinf(value)):
            raw_data[key] = None
        else:
            raw_data[key] = value

    return descriptive_stats, raw_data
