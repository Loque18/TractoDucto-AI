# import tractoducto.config.setup
from fastapi import FastAPI

from tractoducto.modules.health.health_router import router as health_router
from tractoducto.modules.forecast.forecast_router import router as forecast_router
from tractoducto.modules.features.featured_router import router as features_router

app = FastAPI()

app.include_router(health_router)
app.include_router(forecast_router)
app.include_router(features_router)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}
