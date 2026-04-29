from fastapi import APIRouter, HTTPException, Header
from schemas.models import ExpenseCreate
from services.expense_service import add_expense, get_expenses, delete_expense, get_summary
from routers.auth import get_current_user

router = APIRouter()


@router.post("/")
def create_expense(body: ExpenseCreate, authorization: str = Header(...)):
    """Thêm khoản chi tiêu mới."""
    user = get_current_user(authorization)
    try:
        expense = add_expense(user["uid"], body.dict())
        return {"status": "ok", "expense": expense}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/")
def list_expenses(authorization: str = Header(...)):
    """Lấy danh sách chi tiêu của user."""
    user = get_current_user(authorization)
    try:
        expenses = get_expenses(user["uid"])
        return {"expenses": expenses}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{expense_id}")
def remove_expense(expense_id: str, authorization: str = Header(...)):
    """Xóa một khoản chi tiêu."""
    user = get_current_user(authorization)
    try:
        delete_expense(user["uid"], expense_id)
        return {"status": "deleted"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/summary")
def summary(authorization: str = Header(...)):
    """Tổng hợp chi tiêu theo danh mục."""
    user = get_current_user(authorization)
    try:
        return get_summary(user["uid"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
