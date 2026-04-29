from pydantic import BaseModel
from typing import Optional


class TokenRequest(BaseModel):
    id_token: str


class ExpenseCreate(BaseModel):
    amount: float
    category: str
    note: Optional[str] = ""
    date: Optional[str] = None


class ExpenseResponse(BaseModel):
    id: str
    amount: float
    category: str
    note: str
    date: str
    created_at: str
