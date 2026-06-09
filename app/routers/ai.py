from fastapi import APIRouter

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

@router.get("/test")
def test_ai():
    return {"status": "AI route working"}
