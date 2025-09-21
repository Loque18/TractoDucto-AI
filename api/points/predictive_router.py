from fastapi import APIRouter, HTTPException, Path, Depends
from typing import Annotated

from di.di_services import get_predictive_service

from points.predictive_service import PredictiveService

from points.predictive_dto import ForecastPointRequest

router = APIRouter(tags=["Predictive"], prefix="/forecast")


@router.post('/predictive')
def get_predictive_data(
    dto: ForecastPointRequest,
    svc: PredictiveService = Depends(get_predictive_service),
    # point_id: Annotated[str, Path(description="ID of the point")],
):
    """Get predictive data for a specific date."""
    
    try:
        forecast = svc.get_points_forecast(dto)
        return forecast

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing predictive data: {str(e)}")
    