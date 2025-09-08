
from pydantic import BaseModel

class ForecastRequest(BaseModel):
    features: dict[str, float]
