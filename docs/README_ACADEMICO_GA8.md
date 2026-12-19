> Documento histórico de la evidencia académica. No corresponde a la versión actual de producción.

# Gym Sparta — Sistema integrado

## Información académica
- Evidencia: GA8-220501096-AA1-EV01
- Aprendiz: Cristian Restrepo Julio
- Programa: Análisis y Desarrollo de Software
- Ficha: 3532893
- Institución: SENA
- Centro: Centro de Servicios Financieros
- Instructor: Edicson Niño Arevalo

## Descripción
Sistema web académico para la gestión administrativa del
gimnasio Gym Sparta, desarrollado mediante la integración
de componentes frontend, backend y base de datos.

## Tecnologías
- React y Bootstrap
- Vite 6.4.6
- Python 3.10.12
- Flask 3.1.3
- SQLite
- API REST y JSON
- Git y GitHub

## Arquitectura
Frontend React -> API REST Flask -> Base de datos SQLite.

El frontend utiliza un proxy de Vite para comunicarse
con el backend mediante el puerto 5002.

## Módulos integrados
- Autenticación
- Dashboard
- Gestión de clientes
- Planes de membresía
- Pagos y abonos
- Gastos administrativos
- Alertas
- Reportes financieros

## Instalación y ejecución

### Backend
Desde la carpeta backend:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python -m pytest -q
    python run.py

### Frontend
Desde la carpeta frontend, en otra terminal:

    npm ci
    npm run dev

Acceso local: http://127.0.0.1:5173/

Credenciales de demostración retiradas de esta documentación.

## Resultados de las pruebas
Fecha: 16 de diciembre de 2026.

- Pruebas automatizadas: 8 aprobadas de 8.
- Tiempo de ejecución: 14.52 segundos.
- Acceso al dashboard verificado.
- CRUD de clientes verificado.
- Registro de membresía mensual verificado.
- Registro de dos abonos verificado.
- Generación y resolución de alerta de deuda verificada.
- Registro de gastos verificado.
- Reportes y dashboard verificados.
- Persistencia en SQLite verificada.
- Comprobación de integridad SQLite: ok.

## Resultados financieros del escenario de prueba

| Indicador | Resultado |
|---|---:|
| Clientes activos | 1 |
| Membresías vigentes | 1 |
| Ingresos | $60.000 COP |
| Gastos | $15.000 COP |
| Balance | $45.000 COP |
| Deuda pendiente | $0 COP |

## Documentación de la API
Consultar backend/docs/ENDPOINTS.md, que describe
las 18 operaciones HTTP disponibles.

## Alcance y limitaciones
Prototipo académico ejecutado en un entorno local.
No constituye una certificación de seguridad o rendimiento.

La instalación de dependencias frontend reportó dos
vulnerabilidades: una moderada y una alta.
No se aplicaron actualizaciones forzadas.

Los planes constituyen un catálogo fijo, los pagos
se anulan para conservar su historial y los gastos
permiten registro y consulta.

No se verificaron exhaustivamente todos los tipos
de alertas ni todos los escenarios posibles.

Los proyectos académicos anteriores se conservaron
sin modificaciones.

## Compilacion del frontend
Compilacion exitosa con Vite 6.4.6: 35 modulos transformados en 8.51 segundos.

## Repositorio oficial de la evidencia
https://github.com/julio-15-pixel/gym-sparta-integrado.git
