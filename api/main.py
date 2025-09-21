from fastapi import FastAPI
from points.descriptive import router as descriptive_router

app = FastAPI()

app.include_router(descriptive_router)


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
