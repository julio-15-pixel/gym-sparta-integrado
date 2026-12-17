import pytest
from app import create_app
from app.services.membership import today
from datetime import timedelta

H = {'X-Gym-Request':'1'}
@pytest.fixture
def client(tmp_path):
    return create_app({'TESTING':True,'DATABASE':tmp_path/'test.db','ADMIN_PASSWORD':'TestPassword123','SECRET_KEY':'test-only'}).test_client()

def login(c):
    assert c.post('/api/login',json={'username':'admin','password':'TestPassword123'},headers=H).status_code==200

def create(c):
    r=c.post('/api/clients',json={'first_name':'Laura','last_name':'Gomez','phone':'3000000001'},headers=H)
    assert r.status_code==201
    return r.json['id']

def test_auth(client):
    assert client.get('/api/clients').status_code==401
    assert client.post('/api/login',json={},headers=H).status_code==401
    assert client.post('/api/login',json={}).status_code==403
    login(client)
    assert client.get('/api/session').json['admin']=='admin'
    assert client.post('/api/logout',headers=H).status_code==200
    assert client.get('/api/plans').status_code==401

def test_clients(client):
    login(client); i=create(client)
    assert len(client.get('/api/clients').json)==1
    assert client.get(f'/api/clients/{i}').json['first_name']=='Laura'
    assert client.put(f'/api/clients/{i}',json={'first_name':'Laura','last_name':'Gomez','phone':'3110000001'},headers=H).status_code==200
    assert client.get(f'/api/clients/{i}').json['phone']=='3110000001'
    assert client.delete(f'/api/clients/{i}',headers=H).status_code==200
    assert client.get(f'/api/clients/{i}').status_code==404

@pytest.mark.parametrize('payload',[{},[],{'first_name':'','last_name':'G','phone':'1'},{'first_name':'A','last_name':'G','phone':123}])
def test_invalid(client,payload):
    login(client)
    assert client.post('/api/clients',json=payload,headers=H).status_code==400

def test_http_errors(client):
    login(client)
    assert client.post('/api/clients',data='x',headers=H).status_code==415
    assert client.get('/api/unknown').is_json
    assert client.post('/api/plans',headers=H).status_code==405

def test_finance(client):
    login(client); i=create(client); t=today(); start=t+timedelta(days=1) if t.weekday()==6 else t
    assert len(client.get('/api/plans').json)==4
    payload=dict(client_id=i,plan_id=4,start_date=str(start),day=str(t),amount_due=60000,amount=40000,method='efectivo')
    r=client.post('/api/payments',json=payload,headers=H); assert r.status_code==201
    p=r.json['id']
    assert client.get('/api/payments').json[0]['debt']==20000
    assert any(a['type']=='deuda' for a in client.get('/api/alerts').json)
    assert client.post('/api/payments',json=payload,headers=H).status_code==400
    assert client.post(f'/api/payments/{p}/installments',json=dict(amount=20001,day=str(t),method='efectivo'),headers=H).status_code==400
    assert client.post(f'/api/payments/{p}/installments',json=dict(amount=20000,day=str(t),method='efectivo'),headers=H).status_code==201
    assert client.post('/api/expenses',json=dict(concept='Mantenimiento',amount=15000,day=str(t)),headers=H).status_code==201
    for path in ('reports','dashboard'):
        result=client.get('/api/'+path).json
        assert (result['income'],result['expenses'],result['balance'])==(60000,15000,45000)
    assert client.delete(f'/api/clients/{i}',headers=H).status_code==200
    assert client.get(f'/api/clients/{i}').json['active']==0
    assert client.post(f'/api/payments/{p}/cancel',headers=H).status_code==200
    assert client.get('/api/reports').json['income']==0
    assert client.post('/api/payments/999/cancel',headers=H).status_code==404
