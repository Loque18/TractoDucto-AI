from fastapi import Depends

from di.di_instances import get_model, get_xgb_model

from points.predictive_service import PredictiveService


def get_predictive_service(
    model: any = Depends(get_xgb_model)
) -> PredictiveService:
    return PredictiveService(model)