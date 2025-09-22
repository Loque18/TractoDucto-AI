from fastapi import APIRouter, HTTPException, Query, Path, Depends
from typing import Annotated
from datetime import datetime, date, timedelta

from di.di_services import get_predictive_service

from points.predictive_service import PredictiveService

router = APIRouter(tags=["Predictive"], prefix="/forecast")


def validate_forecast_date(date_str: str) -> str:
    """Validate that the date is in the future and within 7 days."""
    try:
        _date = datetime.strptime(date_str, "%Y-%m-%d").date()
        today = date.today()
        max_date = today + timedelta(days=7)

        if _date <= today:
            raise HTTPException(status_code=400, detail="Date must be in the future")

        if _date > max_date:
            raise HTTPException(
                status_code=400, detail="Date is too far in the future (max 7 days)"
            )

        return date_str
    except ValueError:
        raise HTTPException(
            status_code=400, detail="Invalid date format. Use YYYY-MM-DD"
        )


@router.get("/predictive/list")
def list_points_forecast(
    date: Annotated[str, Query(description="Date in YYYY-MM-DD format")],
    svc: PredictiveService = Depends(get_predictive_service),
):
    """List all points with forecast for a specific date."""

    validate_forecast_date(date)

    try:
        forecasts = svc.list_points_forecast(date)
        return forecasts

    except ValueError as e:
        if "date_not_found" in str(e):
            raise HTTPException(status_code=404, detail=str(e))
        elif "point_id_not_found" in str(e):
            raise HTTPException(status_code=404, detail=str(e))
        elif "date_out_of_range" in str(e):
            raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Error processing forecast list: {str(e)}"
        )


@router.get("/predictive/point/{point_id}")
def get_predictive_data(
    point_id: Annotated[str, Path(description="ID of the point")],
    date: Annotated[str, Query(description="Date in YYYY-MM-DD format")],
    svc: PredictiveService = Depends(get_predictive_service),
):
    """Get predictive data for a specific point and date."""

    validate_forecast_date(date)

    try:
        # Create a simple object to pass the parameters
        class ForecastRequest:
            def __init__(self, point_id: str, date: str):
                self.point_id = point_id
                self.date = date

        dto = ForecastRequest(point_id, date)
        forecast = svc.retrieve_point_by_id(dto)
        return forecast

    except HTTPException as e:
        raise e

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Error processing predictive data: {str(e)}"
        )
