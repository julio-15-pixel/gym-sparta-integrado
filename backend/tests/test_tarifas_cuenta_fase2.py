"""La nueva cuenta sustituye el acceso anterior y las tarifas son solo valores de catálogo."""
from app import create_app
from werkzeug.security import generate_password_hash


def test_new_administrator_and_plan_prices(tmp_path):
    password = 'password-de-prueba-2026'
    app = create_app({
        'TESTING': True,
        'DATABASE': str(tmp_path / 'new_admin_test.db'),
        'SECRET_KEY': 'solo-prueba',
        'SESSION_COOKIE_SECURE': False,
        'TRUSTED_HOSTS': None,
        'ADMIN_USERNAME': 'Nevis Jayer',
        'ADMIN_PASSWORD_HASH': generate_password_hash(password),
        'ADMIN_PASSWORD': 'anterior-de-prueba',
    })
    headers = {'X-Gym-Request': '1'}
    with app.test_client() as client:
        assert client.post('/api/login', json={
            'username': 'admin', 'password': password,
        }, headers=headers).status_code == 401
        assert client.post('/api/login', json={
            'username': 'Nevis Jayer', 'password': 'anterior-de-prueba',
        }, headers=headers).status_code == 401
        login = client.post('/api/login', json={
            'username': 'Nevis Jayer', 'password': password,
        }, headers=headers)
        assert login.status_code == 200
        assert login.get_json()['admin'] == 'Nevis Jayer'
        assert client.get('/api/session').get_json()['admin'] == 'Nevis Jayer'
        plans = client.get('/api/plans').get_json()
        assert [(p['id'], p['price']) for p in plans] == [
            (1, 7000), (2, 30000), (3, 55000), (4, 100000),
        ]
