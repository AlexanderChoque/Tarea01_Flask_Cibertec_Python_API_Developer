from flask import Flask
from app.config import Config
from app.database import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Inicializar la base de datos con la app
    db.init_app(app)

    # Importar los modelos para que SQLAlchemy los reconozca
    from app.models.user import User

    @app.route("/")
    def index():
        return "¡Modelo User y Base de datos configurados correctamente!"

    return app