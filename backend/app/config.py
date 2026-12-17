import os
from pathlib import Path

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or os.urandom(32)
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'SpartaDemo2026')
    DATABASE = Path(__file__).resolve().parents[1] / 'data' / 'academic.db'
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
