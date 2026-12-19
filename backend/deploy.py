from pathlib import Path
from flask import send_from_directory, request
from app import create_app

DIST = Path(__file__).resolve().parents[1] / "frontend" / "dist"


def create_site(settings):
    app = create_app(settings)

    @app.get("/")
    @app.get("/login")
    @app.get("/dashboard")
    @app.get("/clientes")
    @app.get("/pagos")
    @app.get("/gastos")
    @app.get("/alertas")
    @app.get("/reportes")
    def frontend():
        return send_from_directory(DIST, "index.html")

    @app.get("/assets/<path:filename>")
    def assets(filename):
        return send_from_directory(DIST / "assets", filename)

    @app.after_request
    def security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        if request.path.startswith("/api/"):
            response.headers["Cache-Control"] = "no-store"
        return response

    return app
