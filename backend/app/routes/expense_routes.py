"""Controladores HTTP del módulo expense."""
from flask import Blueprint, request, jsonify, session, current_app
from datetime import timedelta
from dateutil.relativedelta import relativedelta
from werkzeug.security import check_password_hash, generate_password_hash
from app.models.database import db, rows
from app.middlewares.validators import body, required, money, day, optional_text
from app.services.membership import PLANS, today, payments, alerts

bp = Blueprint('expense', __name__)

@bp.route('/api/expenses',methods=['GET','POST'])
def expenses():
    if request.method=='GET': return jsonify(rows('SELECT * FROM expenses ORDER BY day DESC,id DESC'))
    b=body(); cur=db().execute('INSERT INTO expenses(concept,amount,day,description) VALUES(?,?,?,?)',(required(b['concept']),money(b['amount']),str(day(b['day'])),optional_text(b.get('description','')))); db().commit(); return jsonify(ok=True,id=cur.lastrowid),201
