import firebase_admin
from firebase_admin import credentials, auth, firestore
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize Firebase Admin SDK
SERVICE_ACCOUNT_PATH = os.getenv("FIREBASE_SERVICE_ACCOUNT", "firebase_service_account.json")

if not firebase_admin._apps:
    try:
        cred = credentials.Certificate(SERVICE_ACCOUNT_PATH)
        firebase_admin.initialize_app(cred)
        print("✅ Firebase Admin initialized successfully")
    except Exception as e:
        print(f"⚠️  Firebase Admin init error: {e}")
        # Fallback: initialize without credentials (for testing)
        firebase_admin.initialize_app()

db = firestore.client()


def verify_token(id_token: str) -> dict:
    """Xác thực Firebase ID token và trả về thông tin user."""
    decoded = auth.verify_id_token(id_token)
    return decoded


def get_user(uid: str) -> dict:
    """Lấy thông tin user từ Firebase Auth."""
    user = auth.get_user(uid)
    return {
        "uid": user.uid,
        "email": user.email,
        "display_name": user.display_name,
        "photo_url": user.photo_url,
    }
