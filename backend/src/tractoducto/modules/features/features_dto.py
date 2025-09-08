from pydantic import BaseModel

class FeatureRequest(BaseModel):
    data: dict[str, str | int | float]
