<div align="center">

<img src="frontend/src/assets/gym-esparta-logo.png" width="180" alt="Logo Gym Sparta">

# GYM SPARTA

### Sistema de gestión administrativa

Versión de producción v1.0.0

[Acceder al sistema web](https://gymsparta.pythonanywhere.com)

</div>

---

## Descripción del proyecto

Gym Sparta es una aplicación web desarrollada para centralizar y facilitar la gestión administrativa de un gimnasio real, permitiendo administrar clientes, membresías, pagos, gastos, alertas y reportes financieros desde una única plataforma.

El sistema cuenta con una interfaz adaptable a computadores y dispositivos móviles.

## Aplicación en producción

**URL oficial:** https://gymsparta.pythonanywhere.com

El acceso está restringido a la administración autorizada del gimnasio. No se incluyen credenciales de producción en este repositorio.

## Funcionalidades

| Módulo | Funcionalidad |
|---|---|
| Autenticación | Inicio y cierre de sesión administrativa |
| Dashboard | Indicadores de clientes, membresías, ingresos, gastos y balance |
| Clientes | Registro, consulta, edición y eliminación |
| Membresías | Administración de planes y vigencias |
| Pagos | Registro de pagos completos, abonos y anulaciones |
| Gastos | Registro y consulta de gastos administrativos |
| Alertas | Membresías próximas a vencer, vencimientos y deudas |
| Reportes | Consulta de ingresos, gastos y balance por períodos |

## Planes de membresía

| Plan | Precio (COP) |
|---|---:|
| Diario | $7.000 |
| Semanal | $30.000 |
| Quincenal | $55.000 |
| Mensual | $100.000 |

## Tecnologías

- **Frontend:** React 18, Bootstrap 5 y Vite 6.
- **Backend:** Python 3.10 y Flask 3.1.
- **Base de datos:** SQLite.
- **Comunicación:** API REST y JSON.
- **Pruebas:** Pytest.
- **Versionamiento:** Git y GitHub.
- **Despliegue:** PythonAnywhere mediante WSGI.

## Arquitectura

El sistema utiliza una arquitectura cliente-servidor con separación entre la interfaz, la lógica de negocio y la persistencia de datos.

```text
Frontend React
       |
       | API REST / JSON
       |
Backend Flask
       |
       | SQLite
       |
Base de datos
```

## Estructura del proyecto

```text
gym-sparta-integrado/
├── backend/
│   ├── app/
│   │   ├── middlewares/
│   │   ├── models/
│   │   ├── routes/
│   │   └── services/
│   ├── tests/
│   ├── docs/
│   ├── configurar_admin.py
│   ├── deploy.py
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── pages/
│   │   └── services/
│   └── package.json
├── docs/
└── README.md
```

## Instalación en entorno local

Es necesario tener Python, Node.js, npm y Git instalados.

### Backend

```bash
git clone https://github.com/julio-15-pixel/gym-sparta-integrado.git
cd gym-sparta-integrado/backend

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

python configurar_admin.py
python run.py
```

El configurador solicita una contraseña local de prueba.
No se debe utilizar la contraseña de producción.

### Frontend

En una segunda terminal, desde el proyecto:

```bash
cd frontend
npm ci
npm run dev
```

Una vez iniciados ambos servidores, abrir la dirección local indicada por Vite, habitualmente http://127.0.0.1:5173/.

Esta dirección solo funciona en el equipo que ejecuta los servidores. Para acceder desde Internet, utilizar la URL oficial de producción.

## Pruebas automatizadas

Desde el directorio backend y con el entorno virtual activado:

```bash
python -m pytest -q
```

Resultado de la validación de la versión definitiva realizada el 18 de diciembre de 2026:

**11 pruebas aprobadas de 11.**

## Compilación del frontend

```bash
npm --prefix frontend run build
```

La compilación de la versión definitiva se realizó satisfactoriamente.

## Despliegue

La aplicación se encuentra publicada en PythonAnywhere mediante Flask, WSGI y los recursos compilados del frontend.

El archivo `backend/deploy.py` integra ambos componentes en el entorno de producción.

La configuración privada de autenticación, la clave de sesión y la base de datos de producción se mantienen fuera del repositorio.

## Aspectos pendientes de revisión técnica

- Evaluación de seguridad y limitación de intentos de inicio de sesión.
- Auditoría actualizada de dependencias: una evaluación anterior detectó vulnerabilidades pendientes de revisión.
- Procedimiento de copias de seguridad periódicas.
- Pruebas adicionales de rendimiento y escenarios límite.
- Aceptación formal por parte de la administración del gimnasio.

## Documentación

- [Documentación de la API](backend/docs/ENDPOINTS.md)
- [Documentación académica histórica](docs/README_ACADEMICO_GA8.md)

## Autor

**Cristian Restrepo Julio**

Desarrollador de software — Análisis y Desarrollo de Software, SENA.

## Versión

v1.0.0 — Primera versión de producción.

