from fastapi import APIRouter

router = APIRouter(tags=["Health"], prefix="/health")

@router.get("/")
def health():
    return {"status": "ok"}