from services.firebase_admin_service import db
from datetime import datetime


def add_expense(uid: str, data: dict) -> dict:
    """Lưu một khoản chi tiêu mới vào Firestore."""
    doc_ref = db.collection("users").document(uid).collection("expenses").document()
    expense = {
        "id": doc_ref.id,
        "amount": data["amount"],
        "category": data["category"],
        "note": data.get("note", ""),
        "date": data.get("date", datetime.utcnow().isoformat()),
        "created_at": datetime.utcnow().isoformat(),
    }
    doc_ref.set(expense)
    return expense


def get_expenses(uid: str) -> list:
    """Đọc tất cả chi tiêu của user từ Firestore."""
    docs = (
        db.collection("users")
        .document(uid)
        .collection("expenses")
        .order_by("created_at", direction="DESCENDING")
        .stream()
    )
    return [doc.to_dict() for doc in docs]


def delete_expense(uid: str, expense_id: str) -> bool:
    """Xóa một khoản chi tiêu."""
    db.collection("users").document(uid).collection("expenses").document(expense_id).delete()
    return True


def get_summary(uid: str) -> dict:
    """Tổng hợp chi tiêu theo danh mục."""
    expenses = get_expenses(uid)
    summary = {}
    total = 0
    for e in expenses:
        cat = e.get("category", "Khác")
        amt = e.get("amount", 0)
        summary[cat] = summary.get(cat, 0) + amt
        total += amt
    return {"total": total, "by_category": summary, "count": len(expenses)}
