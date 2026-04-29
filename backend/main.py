from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, expenses
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Chi Tiêu API", version="1.0.0")

origins = [os.getenv("FRONTEND_URL", "http://localhost:5500"), "http://localhost:5500", "http://127.0.0.1:5500"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(expenses.router, prefix="/expenses", tags=["expenses"])

@app.get("/")
def root():
    return {"message": "Chi Tiêu API đang chạy 🚀"}

@app.get("/health")
def health():
    return {"status": "ok"}
