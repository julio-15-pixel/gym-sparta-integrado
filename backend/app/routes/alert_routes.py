"""Controladores HTTP del módulo alert."""
from flask import Blueprint, request, jsonify, session, current_app
from datetime import timedelta
from dateutil.relativedelta import relativedelta
from werkzeug.security import check_password_hash, generate_password_hash
from app.models.database import db, rows
from app.middlewares.validators import body, required, money, day, optional_text
from app.services.membership import PLANS, today, payments, alerts

bp = Blueprint('alert', __name__)

@bp.get('/api/alerts')
def get_alerts(): return jsonify(alerts(payments()))
