from fastapi import APIRouter, HTTPException
from config import settings
import math

router = APIRouter(tags=["Descriptive"], prefix="/points")


@router.get("/{point_id}/descriptive")
def get_point_descriptive(point_id: str, date: str):
    try:
        # Retrieve data for the specific point and date
        row = _get_point_data(point_id, date)

        # Format the data into descriptive statistics and clean raw data
        descriptive_stats, raw_data = _format_descriptive_data(row)

        return {
            "point_id": point_id,
            "date": date,
            "criticidad": row.get("criticidad", None),
            "descriptive_data": descriptive_stats,
            "raw_data": raw_data,
        }

    except Exception as e:
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=500, detail=f"Error processing data: {str(e)}")


def _get_point_data(point_id: str, date: str):
    """Retrieve and filter data for a specific point and date."""
    df = settings.dataset
    filtered_data = df[(df["abscisa"] == point_id) & (df["fecha"] == date)]

    if filtered_data.empty:
        raise HTTPException(
            status_code=404, detail=f"No data found for point {point_id} on date {date}"
        )

    return filtered_data.iloc[0]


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
