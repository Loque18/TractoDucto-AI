from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from points.descriptive import router as descriptive_router
from points.predictive_router import router as predictive_router


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(descriptive_router)
app.include_router(predictive_router)


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
