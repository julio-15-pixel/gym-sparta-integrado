"""Regresión de fase 2: el primer abono activa la membresía vigente."""
from datetime import date

from app import create_app
from app.routes import payment_routes, report_routes
from app.services import membership


def test_visible_membership_states():
    clients = [{'id': i, 'active': int(i != 8)} for i in range(1, 10)]
    def payment(client_id, state, amount_paid, canceled=0):
        return dict(client_id=client_id, state=state, amount_paid=amount_paid, canceled=canceled)
    ps = [
        payment(2, 'en_espera', 25000),
        payment(3, 'activa', 60000),
        payment(4, 'en_espera', 0),
        payment(5, 'activa', 60000, canceled=1),
        payment(6, 'vencida', 60000),
        payment(6, 'vencida', 0),
        payment(7, 'inactiva', 60000),
        payment(8, 'activa', 60000),
        payment(9, 'vencida', 60000),
        payment(9, 'por_vencer', 10000),
    ]
    result = membership.clients_with_membership_status(clients, ps)
    assert [c['membership_status'] for c in result] == [
        'pendiente', 'activo', 'activo', 'pendiente', 'pendiente',
        'vencido', 'pendiente', 'inactivo', 'activo',
    ]
    assert result[0]['active'] == 1  # Debe poder recibir el primer pago.
    assert 'membership_status' not in clients[0]  # No altera el registro original.


def test_client_activation_with_confirmed_payment_and_cancellation(tmp_path, monkeypatch):
    today = date(2026, 12, 18)
    for module in (membership, payment_routes, report_routes):
        monkeypatch.setattr(module, 'today', lambda: today)
    app = create_app({
        'TESTING': True,
        'DATABASE': str(tmp_path / 'membership_status_test.db'),
        'SECRET_KEY': 'fase2-test-only',
        'SESSION_COOKIE_SECURE': False,
        'TRUSTED_HOSTS': None,
    })
    headers = {'X-Gym-Request': '1'}
    with app.test_client() as client:
        with client.session_transaction() as session:
            session['admin'] = 'admin'

        created = client.post('/api/clients', json={
            'first_name': 'Cliente', 'last_name': 'Prueba', 'phone': '3000000001',
        }, headers=headers)
        assert created.status_code == 201
        cid = created.get_json()['id']
        assert client.get('/api/clients').get_json()[0]['membership_status'] == 'pendiente'
        assert client.get(f'/api/clients/{cid}').get_json()['active'] == 1
        assert client.get('/api/dashboard').get_json()['active'] == 0

        registered = client.post('/api/payments', json={
            'client_id': cid, 'plan_id': 4, 'start_date': str(today),
            'day': str(today), 'amount_due': 60000, 'amount': 25000,
            'method': 'efectivo',
        }, headers=headers)
        assert registered.status_code == 201
        pid = registered.get_json()['id']
        assert client.get(f'/api/clients/{cid}').get_json()['membership_status'] == 'activo'
        assert client.get('/api/dashboard').get_json()['active'] == 1
        assert client.get('/api/payments').get_json()[0]['status'] == 'pendiente'

        installment = client.post(f'/api/payments/{pid}/installments', json={
            'amount': 35000, 'day': str(today), 'method': 'efectivo',
        }, headers=headers)
        assert installment.status_code == 201
        assert client.get(f'/api/clients/{cid}').get_json()['membership_status'] == 'activo'
        assert client.get('/api/payments').get_json()[0]['status'] == 'pagado'

        cancelled = client.post(f'/api/payments/{pid}/cancel', json={}, headers=headers)
        assert cancelled.status_code == 200
        assert client.get(f'/api/clients/{cid}').get_json()['membership_status'] == 'pendiente'
        assert client.get('/api/dashboard').get_json()['active'] == 0
