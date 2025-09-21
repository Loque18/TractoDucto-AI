from fastapi import APIRouter, HTTPException
from config import settings
import math
from datetime import datetime, timedelta

router = APIRouter(tags=["Descriptive"], prefix="/points")


@router.get("/{point_id}/descriptive")
def get_point_descriptive(point_id: str, date: str):
    try:
        # Generate 7-day date range starting from input date
        start_date = datetime.strptime(date, "%Y-%m-%d")
        date_range = [(start_date + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(7)]

        # Get coordinates for the point (same for all days)
        coordinates = _get_coordinates(point_id)

        segments = []

        for current_date in date_range:
            try:
                # Try to get data for this specific date and point
                row = _get_point_data(point_id, current_date)

                # Format the data into descriptive statistics and clean raw data
                descriptive_stats, raw_data = _format_descriptive_data(row)

                # Map to frontend expected format
                variables = {}
                if 'lluvia_dia' in row and row['lluvia_dia'] is not None:
                    rain_value = float(row['lluvia_dia']) if row['lluvia_dia'] != '' else None
                    if rain_value is not None and (math.isnan(rain_value) or math.isinf(rain_value)):
                        rain_value = None
                    if rain_value is not None:
                        variables['rain_mm'] = rain_value

                if 'crudo' in row and row['crudo'] is not None:
                    oil_value = float(row['crudo']) if row['crudo'] != '' else None
                    if oil_value is not None and (math.isnan(oil_value) or math.isinf(oil_value)):
                        oil_value = None
                    if oil_value is not None:
                        variables['oil_volume_lt'] = oil_value

                segment = {
                    "segment_id": point_id,
                    "date": current_date,
                    "coordinates": [coordinates, coordinates] if coordinates else None,
                    "variables": variables,
                    "target": {
                        "criticidad": row.get("criticidad", None)
                    },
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
    coord_row = coord_df[coord_df['abscisa'] == point_id]

    if coord_row.empty:
        return None

    row = coord_row.iloc[0]
    lat = row.get('Y', None)
    lng = row.get('X', None)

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
