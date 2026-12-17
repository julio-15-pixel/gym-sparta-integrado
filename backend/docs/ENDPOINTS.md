# API Gym Sparta — 18 operaciones
Base local: `http://127.0.0.1:5002`. JSON. Mantener la cookie de sesión obtenida en login. Todas las solicitudes POST, PUT y DELETE requieren `X-Gym-Request: 1`. Para cuerpos JSON usar `Content-Type: application/json`.

| Método | Ruta | Entrada | Éxito |
|---|---|---|---|
| POST | /api/login | username, password | 200 admin |
| GET | /api/session | ninguna | 200 admin o null |
| POST | /api/logout | ninguna | 200 ok |
| GET | /api/plans | ninguna | 200 lista |
| GET | /api/clients | ninguna | 200 lista |
| GET | /api/clients/{id} | ID entero | 200 cliente |
| POST | /api/clients | first_name, last_name, phone; opcionales document, email, notes | 201 ok, id |
| PUT | /api/clients/{id} | mismos campos que POST | 200 ok |
| DELETE | /api/clients/{id} | ID | 200 ok; desactiva si hay pagos |
| GET | /api/payments | ninguna | 200 lista con deuda, estado y plan |
| POST | /api/payments | client_id, plan_id, start_date, day, amount_due, amount, method | 201 ok, id |
| POST | /api/payments/{id}/installments | amount, day, method | 201 ok |
| POST | /api/payments/{id}/cancel | ID | 200 ok |
| GET | /api/expenses | ninguna | 200 lista |
| POST | /api/expenses | concept, amount, day; description opcional | 201 ok, id |
| GET | /api/alerts | ninguna | 200 lista |
| GET | /api/reports | start, end opcionales | 200 income, expenses, balance, byPlan, byExpense, clients, active, alerts, payments |
| GET | /api/dashboard | mismos filtros | 200 mismo esquema |

Fechas ISO YYYY-MM-DD; importes enteros positivos COP; métodos efectivo o transferencia. Planes 1 diario, 2 semanal, 3 quincenal (14 días), 4 mensual calendario. Inicio no domingo; fecha de pago no futura; no solapamiento; abono no superior a deuda. Diario válido el día de inicio, demás planes con fin exclusivo. Reportes suman abonos no anulados y gastos del periodo.

Ejemplo cliente: `{"first_name":"Laura","last_name":"Gomez","phone":"3000000001"}`. Respuesta de creación: `{"ok":true,"id":1}` (ID ilustrativo).

Errores JSON con campo error: 400 datos inválidos, 401 sin sesión o credenciales incorrectas, 403 falta cabecera, 404 recurso inexistente, 405 método no permitido, 415 contenido no JSON. Las rutas protegidas requieren sesión antes de validar datos. No se promete CRUD completo de todos los recursos: los planes son catálogo fijo, gastos registro/consulta y pagos conservan historial mediante anulación.
