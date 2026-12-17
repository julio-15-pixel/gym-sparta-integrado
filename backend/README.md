# Gym Sparta API — GA7-220501096-AA5-EV03
Cristian Restrepo Julio — ADSO, SENA.

Adaptación independiente del backend académico React/Flask anterior. No modifica el proyecto original. API Flask, SQLite, sesiones, validación y consultas parametrizadas. Las rutas actúan como controladores HTTP; la lógica compartida de membresías y alertas está en services, acceso a datos en models y validaciones en middlewares.

## Ejecución local (Python 3.10+)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
python run.py
```
Puerto 5002 para no interferir con la API EV01. Usuario demo admin, contraseña SpartaDemo2026. Configurar ADMIN_PASSWORD y SECRET_KEY mediante variables de entorno para otros usos. La base de datos se crea automáticamente en data/ y no se versiona. Las pruebas usan una base temporal y credenciales de prueba.

## Documentación
Consultar docs/ENDPOINTS.md. Repositorio GitHub: https://github.com/julio-15-pixel/gym-sparta-integrado

## Resultados de las pruebas automatizadas

Fecha de verificación: 16 de diciembre de 2026.

| Indicador | Resultado |
|---|---|
| Python | 3.10.12 |
| Flask | 3.1.3 |
| Pytest | 8.4.2 |
| Pruebas ejecutadas | 8 |
| Pruebas aprobadas | 8 |
| Pruebas fallidas | 0 |
| Porcentaje de aprobación | 100 % |
| Tiempo de ejecución | 14.45 segundos |
| Inicio del servidor Flask | Correcto |
| Puerto | 5002 |

Se verificaron los casos automatizados de autenticación,
gestión de clientes, validación de datos, errores HTTP
y gestión financiera.

Los resultados corresponden a los casos evaluados y no
constituyen una certificación de seguridad para producción.

## Alcance y limitaciones
Prototipo académico local, no apto para producción: no incluye gestión de administradores, TLS, limitación de intentos, auditoría, protección integral CSRF ni garantías de concurrencia financiera. Los planes son fijos, gastos solo registro/consulta y pagos se anulan en lugar de eliminar. Las alertas se calculan sobre los pagos existentes. No se ha comprobado integración con el frontend anterior después de los ajustes.
