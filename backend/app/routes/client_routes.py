"""Controladores HTTP del módulo client."""
from flask import Blueprint, request, jsonify, session, current_app
from datetime import timedelta
from dateutil.relativedelta import relativedelta
from werkzeug.security import check_password_hash, generate_password_hash
from app.models.database import db, rows
from app.middlewares.validators import body, required, money, day, optional_text
from app.services.membership import PLANS, today, payments, alerts, clients_with_membership_status

bp = Blueprint('client', __name__)

@bp.route('/api/clients',methods=['GET','POST'])
@bp.route('/api/clients/<int:id>',methods=['GET','PUT','DELETE'])
def clients(id=None):
    if request.method=='GET':
        if id is None: return jsonify(clients_with_membership_status(rows('SELECT * FROM clients ORDER BY last_name,first_name'), payments()))
        found=rows('SELECT * FROM clients WHERE id=?',(id,))
        return jsonify(clients_with_membership_status(found, payments())[0]) if found else (jsonify(error='Cliente no encontrado'),404)
    conn=db()
    if id is not None and not rows('SELECT id FROM clients WHERE id=?',(id,)): return jsonify(error='Cliente no encontrado'),404
    if request.method=='DELETE':
        if rows('SELECT id FROM payments WHERE client_id=?',(id,)): conn.execute('UPDATE clients SET active=0 WHERE id=?',(id,))
        else: conn.execute('DELETE FROM clients WHERE id=?',(id,))
    else:
        b=body(); vals=[required(b.get(k)) for k in ('first_name','last_name','phone')]+[optional_text(b.get('document') or '') or None,optional_text(b.get('email','')),optional_text(b.get('notes',''))]
        if any(len(v)>limit for v,limit in zip(vals[:3],[80,80,30])): raise ValueError('Longitud excedida')
        if id is None: cur=conn.execute('INSERT INTO clients(first_name,last_name,phone,document,email,notes) VALUES(?,?,?,?,?,?)',vals)
        else: conn.execute('UPDATE clients SET first_name=?,last_name=?,phone=?,document=?,email=?,notes=? WHERE id=?',vals+[id])
    conn.commit()
    if request.method=='POST': return jsonify(ok=True,id=cur.lastrowid),201
    return jsonify(ok=True)
