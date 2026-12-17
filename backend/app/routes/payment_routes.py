"""Controladores HTTP del módulo payment."""
from flask import Blueprint, request, jsonify, session, current_app
from datetime import timedelta
from dateutil.relativedelta import relativedelta
from werkzeug.security import check_password_hash, generate_password_hash
from app.models.database import db, rows
from app.middlewares.validators import body, required, money, day, optional_text
from app.services.membership import PLANS, today, payments, alerts

bp = Blueprint('payment', __name__)

@bp.route('/api/payments',methods=['GET','POST'])
def payment():
    if request.method=='GET': return jsonify(payments())
    b=body(); c=int(b['client_id']); plan=next((p for p in PLANS if p['id']==int(b['plan_id'])),None)
    if not plan or not rows('SELECT id FROM clients WHERE id=? AND active=1',(c,)): raise ValueError('Cliente o plan inválido')
    start=day(b['start_date']); paydate=day(b['day']); due=money(b['amount_due']); amount=money(b['amount']); method=required(b['method'])
    if start.weekday()==6 or paydate>today() or start<paydate or amount>due or method not in ('efectivo','transferencia'): raise ValueError('Fecha, método o importe inválido')
    end=start+ (relativedelta(months=1) if plan['days'] is None else timedelta(days=plan['days']))
    exclusive=end if end!=start else end+timedelta(days=1)
    for p in payments():
        if p['client_id']==c and not p['canceled']:
            a,z=day(p['start_date']),day(p['end_date']); z=z if z!=a else z+timedelta(days=1)
            if start<z and a<exclusive: raise ValueError('Membresías superpuestas')
    conn=db(); cur=conn.execute('INSERT INTO payments(client_id,plan_id,start_date,end_date,amount_due) VALUES(?,?,?,?,?)',(c,plan['id'],str(start),str(end),due)); conn.execute('INSERT INTO installments(payment_id,amount,day,method) VALUES(?,?,?,?)',(cur.lastrowid,amount,str(paydate),method)); conn.commit(); return jsonify(ok=True,id=cur.lastrowid),201
@bp.post('/api/payments/<int:id>/installments')
def installment(id):
    p=next((p for p in payments() if p['id']==id),None); b=body(); amount=money(b['amount']); d=day(b['day']); method=required(b['method'])
    if not p: return jsonify(error='Pago no encontrado'),404
    if p['canceled'] or amount>p['debt'] or d>today() or method not in ('efectivo','transferencia'): raise ValueError('Abono inválido')
    first=rows('SELECT MIN(day) AS day FROM installments WHERE payment_id=?',(id,))[0]['day']
    if str(d)<first: raise ValueError('Fecha anterior al primer pago')
    db().execute('INSERT INTO installments(payment_id,amount,day,method) VALUES(?,?,?,?)',(id,amount,str(d),method)); db().commit(); return jsonify(ok=True),201
@bp.post('/api/payments/<int:id>/cancel')
def cancel(id):
    if not rows('SELECT id FROM payments WHERE id=?',(id,)): return jsonify(error='Pago no encontrado'),404
    db().execute('UPDATE payments SET canceled=1 WHERE id=?',(id,)); db().commit(); return jsonify(ok=True)
