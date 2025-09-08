from fastapi import APIRouter

from tractoducto.modules.forecast.forecast_dto import ForecastRequest

router = APIRouter(tags=["Forecast"], prefix="/forecast")

@router.post("")
def forecast(request: ForecastRequest):
    """
    Recibe features y devuelve predicciones del modelo
    (ejemplo maqueta).
    """
    # Aquí se haría la inferencia real con tu modelo de ML
    prediction = sum(request.features.values()) * 0.5  # dummy

    return {
        "features": request.features,
        "forecast": prediction,
        "message": "Predicción calculada correctamente 📈"
    }