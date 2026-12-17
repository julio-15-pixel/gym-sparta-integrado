import sqlite3
from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException
from app.config import Config
from app.models.database import close
from app.middlewares.security import protect
from app.routes import auth_routes, plan_routes, client_routes, payment_routes, expense_routes, alert_routes, report_routes

def create_app(config=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    if config: app.config.update(config)
    app.teardown_appcontext(close)
    app.before_request(protect)
    for module in (auth_routes, plan_routes, client_routes, payment_routes, expense_routes, alert_routes, report_routes):
        app.register_blueprint(module.bp)

    @app.errorhandler(HTTPException)
    def http_error(error):
        response = error.get_response()
        response.set_data(app.json.dumps({'error': error.description}))
        response.content_type = 'application/json'
        return response

    @app.errorhandler(ValueError)
    @app.errorhandler(KeyError)
    @app.errorhandler(TypeError)
    @app.errorhandler(sqlite3.IntegrityError)
    def invalid(error):
        return jsonify(error='Datos inválidos o duplicados'),400
    return app
