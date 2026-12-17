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
    b=body(); password=current_app.config['ADMIN_PASSWORD']
    if optional_text(b.get('username','')).lower()=='admin' and check_password_hash(generate_password_hash(password),b.get('password','') if isinstance(b.get('password',''),str) else ''):
        session.clear(); session['admin']='admin'; return jsonify(admin='admin')
    return jsonify(error='Credenciales incorrectas'),401
@bp.get('/api/session')
def current(): return jsonify(admin=session.get('admin'))
@bp.post('/api/logout')
def logout(): session.clear(); return jsonify(ok=True)
