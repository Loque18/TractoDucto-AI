from fastapi import APIRouter, HTTPException, Path, Depends

from di.di_services import get_predictive_service

from points.predictive_service import PredictiveService

from points.predictive_dto import ForecastPointRequest, ForecastPointsListRequest

router = APIRouter(tags=["Predictive"], prefix="/forecast")

@router.post("/predictive/list")
def list_points_forecast(
    dto: ForecastPointsListRequest,
    svc: PredictiveService = Depends(get_predictive_service),
):
    """List all points with forecast for a specific date."""

    try:
        forecasts = svc.list_points_forecast(dto.date)
        return forecasts

    except ValueError as e:
        if "date_not_found" in str(e):
            raise HTTPException(status_code=404, detail=str(e))
        elif "point_id_not_found" in str(e):
            raise HTTPException(status_code=404, detail=str(e))
        elif "date_out_of_range" in str(e):
            raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing forecast list: {str(e)}")

@router.post('/predictive/point')
def get_predictive_data(
    dto: ForecastPointRequest,
    svc: PredictiveService = Depends(get_predictive_service),
    # point_id: Annotated[str, Path(description="ID of the point")],
):
    """Get predictive data for a specific date."""
    
    try:
        forecast = svc.retrieve_point_by_id(dto)
        return forecast

    except HTTPException as e:
        raise e
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing predictive data: {str(e)}")
    