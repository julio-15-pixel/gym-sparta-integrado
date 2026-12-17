"""Controladores HTTP del módulo report."""
from flask import Blueprint, request, jsonify, session, current_app
from datetime import timedelta
from dateutil.relativedelta import relativedelta
from werkzeug.security import check_password_hash, generate_password_hash
from app.models.database import db, rows
from app.middlewares.validators import body, required, money, day, optional_text
from app.services.membership import PLANS, today, payments, alerts

bp = Blueprint('report', __name__)

@bp.get('/api/reports')
@bp.get('/api/dashboard')
def reports():
    start=str(day(request.args.get('start',str(today().replace(day=1))))); end=str(day(request.args.get('end',str(today()))))
    if start>end: raise ValueError('Periodo inválido')
    inc=rows('SELECT p.plan_id,SUM(i.amount) AS amount FROM installments i JOIN payments p ON p.id=i.payment_id WHERE p.canceled=0 AND i.day BETWEEN ? AND ? GROUP BY p.plan_id',(start,end)); out=rows('SELECT concept,SUM(amount) AS amount FROM expenses WHERE day BETWEEN ? AND ? GROUP BY concept',(start,end)); income=sum(x['amount'] for x in inc); expense=sum(x['amount'] for x in out); ps=payments()
    return jsonify(income=income,expenses=expense,balance=income-expense,byPlan=[{'concept':PLANS[x['plan_id']-1]['name'],'amount':x['amount']} for x in inc],byExpense=out,clients=rows('SELECT COUNT(*) AS n FROM clients WHERE active=1')[0]['n'],active=len({p['client_id'] for p in ps if p['state'] in ('activa','por_vencer','en_espera')}),alerts=alerts(ps),payments=ps[:5])
