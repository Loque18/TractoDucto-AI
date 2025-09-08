from fastapi import APIRouter

from tractoducto.modules.features.features_dto import FeatureRequest

router = APIRouter(tags=["Features"], prefix="/features")

@router.post("")
def get_features(request: FeatureRequest):
    """
    Recibe datos en bruto y devuelve las features procesadas
    (ejemplo maqueta).
    """
    processed = {k: str(v).upper() for k, v in request.data.items()}

    return {
        "input": request.data,
        "features": processed,
        "message": "Features generadas correctamente 🚀"
    }
