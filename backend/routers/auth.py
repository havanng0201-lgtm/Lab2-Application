from fastapi import APIRouter, HTTPException, Header
from schemas.models import TokenRequest
from services.firebase_admin_service import verify_token, get_user

router = APIRouter()


def get_current_user(authorization: str = Header(...)):
    """Dependency: lấy user từ Bearer token."""
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token không hợp lệ")
    token = authorization.split(" ")[1]
    try:
        decoded = verify_token(token)
        return decoded
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Token lỗi: {str(e)}")


@router.post("/login")
def login(body: TokenRequest):
    """Xác thực Firebase ID token từ frontend."""
    try:
        decoded = verify_token(body.id_token)
        user = get_user(decoded["uid"])
        return {"status": "ok", "user": user}
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))


@router.get("/me")
def me(authorization: str = Header(...)):
    """Trả về thông tin user hiện tại."""
    user_data = get_current_user(authorization)
    try:
        user = get_user(user_data["uid"])
        return user
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
