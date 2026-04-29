# MSSV: 24120045

# Họ tên: Nguyễn Văn Hạ

# Lớp: 24CTT5

---

# 💰 Ví Tiền – Quản Lý Chi Tiêu

Ứng dụng quản lý chi tiêu cá nhân sử dụng **Firebase Authentication + FastAPI + Firestore**.

## 📁 Cấu trúc thư mục

```text
project/
├── frontend/
│   └── index.html                    # Giao diện HTML/CSS/JS thuần
│
├── backend/
│   ├── main.py                       # FastAPI entrypoint
│   │
│   ├── routers/
│   │   ├── auth.py                   # /auth/login, /auth/me
│   │   └── expenses.py               # API CRUD chi tiêu
│   │
│   ├── schemas/
│   │   └── models.py                 # Pydantic models
│   │
│   └── services/
│       ├── firebase_admin_service.py # Firebase Admin SDK
│       └── expense_service.py        # Firestore CRUD
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Cài đặt và chạy chương trình

## 1. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

---

## 2. Cấu hình Firebase

* Truy cập **Firebase Console**
* Chọn **Project Settings**
* Vào tab **Service accounts**
* Nhấn **Generate new private key**

Sau đó lưu file JSON vào:

```text
backend/firebase_service_account.json
```

---

## 3. Chạy Backend

```bash
cd backend
cp .env.example .env
uvicorn main:app --reload --port 8000
```

Sau khi chạy thành công:

```text
- Kiểm tra server: http://localhost:8000
- API Docs: http://localhost:8000/docs
```

---

## 4. Cấu hình Frontend

Mở file:

```text
frontend/index.html
```

Tìm đoạn:

```javascript
const firebaseConfig = {
```

và điền thông tin lấy từ:

**Firebase Console → Project Settings → General → Your apps**

---

## 5. Mở Frontend

- Chuột phải vào `frontend/index.html` → Open with Live Server
- Trình duyệt mở tại http://localhost:5500

Hoặc dùng Python:
```bash
cd frontend
python -m http.server 5500
```

---

# 🚀 Các Endpoint Backend

| Method | Endpoint          | Mô tả                             |
| ------ | ----------------- | --------------------------------- |
| GET    | /                 | Kiểm tra backend hoạt động        |
| GET    | /health           | Kiểm tra trạng thái hệ thống      |
| POST   | /auth/login       | Xác thực Firebase Token           |
| GET    | /auth/me          | Lấy thông tin người dùng hiện tại |
| POST   | /expenses/        | Thêm khoản chi tiêu               |
| GET    | /expenses/        | Lấy danh sách chi tiêu            |
| DELETE | /expenses/{id}    | Xóa khoản chi tiêu                |
| GET    | /expenses/summary | Tổng hợp chi tiêu theo danh mục   |

---

# 🔥 Firebase Setup

## Bước 1: Bật Authentication

Vào:

```text
Authentication → Sign-in method
```

Bật:

* Email/Password
* Google Sign-in

---

## Bước 2: Tạo Firestore Database

Vào:

```text
Firestore Database
```

Chọn:

```text
Mode: Production
```

---

## Bước 3: Firestore Rules (Development)

```javascript
rules_version = '2';

service cloud.firestore {
  match /databases/{database}/documents {
    match /users/{uid}/{document=**} {
      allow read, write: if request.auth != null
                          && request.auth.uid == uid;
    }
  }
}
```

---

# 🎥 Video Demo

Link demo:

https://youtu.be/X8D6zRN3lxA
