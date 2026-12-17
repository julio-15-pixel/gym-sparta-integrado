"""Controladores HTTP del módulo plan."""
from flask import Blueprint, request, jsonify, session, current_app
from datetime import timedelta
from dateutil.relativedelta import relativedelta
from werkzeug.security import check_password_hash, generate_password_hash
from app.models.database import db, rows
from app.middlewares.validators import body, required, money, day, optional_text
from app.services.membership import PLANS, today, payments, alerts

bp = Blueprint('plan', __name__)

@bp.get('/api/plans')
def plans(): return jsonify(PLANS)
