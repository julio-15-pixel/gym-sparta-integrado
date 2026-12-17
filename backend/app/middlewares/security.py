from flask import request, session, jsonify

def protect():
    if request.path.startswith('/api/') and request.path not in ['/api/login','/api/session'] and not session.get('admin'):
        return jsonify(error='Inicia sesión'),401
    if request.method in ('POST','PUT','DELETE') and request.path.startswith('/api/') and request.headers.get('X-Gym-Request')!='1':
        return jsonify(error='Solicitud no autorizada'),403
