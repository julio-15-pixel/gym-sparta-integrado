"""Controladores HTTP del módulo auth."""
from flask import Blueprint, request, jsonify, session, current_app
from datetime import timedelta
from dateutil.relativedelta import relativedelta
from werkzeug.security import check_password_hash, generate_password_hash
from app.models.database import db, rows
from app.middlewares.validators import body, required, money, day, optional_text
from app.services.membership import PLANS, today, payments, alerts

bp = Blueprint('auth', __name__)

@bp.post('/api/login')
def login():
    b = body()
    username = current_app.config.get('ADMIN_USERNAME', 'admin')
    submitted = b.get('username', '')
    password = b.get('password', '')
    if not isinstance(submitted, str) or not isinstance(password, str):
        return jsonify(error='Credenciales incorrectas'),401
    # Compatibilidad con las configuraciones académicas y pruebas anteriores.
    # Cuando se configura un hash nuevo, nunca se consulta la contraseña anterior.
    password_hash = current_app.config.get('ADMIN_PASSWORD_HASH')
    if password_hash is None:
        password_hash = generate_password_hash(current_app.config['ADMIN_PASSWORD'])
    if submitted.strip().casefold() == username.casefold() and check_password_hash(password_hash, password):
        session.clear()
        session['admin'] = username
        return jsonify(admin=username)
    return jsonify(error='Credenciales incorrectas'),401
@bp.get('/api/session')
def current(): return jsonify(admin=session.get('admin'))
@bp.post('/api/logout')
def logout(): session.clear(); return jsonify(ok=True)
