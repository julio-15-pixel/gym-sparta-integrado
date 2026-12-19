from datetime import datetime
from zoneinfo import ZoneInfo
from app.models.database import rows
from app.middlewares.validators import day

PLANS = [{'id': i, 'name': n, 'price': p, 'days': d} for i,n,p,d in [(1,'Diaria',7000,0),(2,'Semanal',30000,7),(3,'Quincenal',55000,14),(4,'Mensual',100000,None)]]

def today():
    return datetime.now(ZoneInfo('America/Bogota')).date()

def paid(p): return p['amount_paid']

def payments():
    result=rows('''SELECT p.*, c.first_name||' '||c.last_name AS client, COALESCE((SELECT SUM(amount) FROM installments WHERE payment_id=p.id),0) AS amount_paid FROM payments p JOIN clients c ON c.id=p.client_id ORDER BY p.id DESC''')
    for p in result:
        p['plan']=PLANS[p['plan_id']-1]['name']; p['debt']=0 if p['canceled'] else p['amount_due']-paid(p)
        p['status']='anulado' if p['canceled'] else ('pendiente' if p['debt'] else 'pagado')
        start,end=day(p['start_date']),day(p['end_date']); t=today()
        p['state']='inactiva' if p['canceled'] or t<start else ('vencida' if (t>end if start==end else t>=end) else ('en_espera' if p['debt'] else ('por_vencer' if start!=end and (end-t).days<=1 else 'activa')))
    return result

def clients_with_membership_status(clients, ps):
    """Estado visible según pagos confirmados y vigencia, independiente de active."""
    priority = {'pendiente': 1, 'vencido': 0, 'activo': 2}
    states = {}
    for p in ps:
        if p['canceled']:
            continue
        if p['amount_paid'] > 0 and p['state'] in ('activa', 'por_vencer', 'en_espera'):
            status = 'activo'
        elif p['state'] == 'vencida':
            if p['amount_paid'] <= 0:
                continue
            status = 'vencido'
        else:
            status = 'pendiente'
        client_id = p['client_id']
        if client_id not in states or priority[status] > priority[states[client_id]]:
            states[client_id] = status
    return [
        dict(c, membership_status=states.get(c['id'], 'pendiente') if c['active'] else 'inactivo')
        for c in clients
    ]

def alerts(ps):
    return [{'id':f"{p['id']}-{kind}",'client':p['client'],'type':kind,'message':msg} for p in ps if not p['canceled'] for kind,msg in ([('deuda',f"Saldo pendiente: $ {p['debt']:,}".replace(',','.'))] if p['debt'] else []) + ([(p['state'],f"Vencimiento: {p['end_date']}")] if p['state']=='vencida' else ([('por_vencer',f"Vencimiento: {p['end_date']}")] if p['start_date']!=p['end_date'] and 0<(day(p['end_date'])-today()).days<=1 else []))]
