from flask import Flask, redirect, url_for
from app.config import Config
from app.database import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    with app.app_context():
        db.create_all()

    # Registrar Blueprints
    from app.routes.user_routes import user_bp
    from app.routes.api_routes import api_bp
    
    app.register_blueprint(user_bp)
    app.register_blueprint(api_bp)  # Prefijo /api configurado internamente

    @app.route("/")
    def index():
        return redirect(url_for('user_bp.list_users'))

    return app