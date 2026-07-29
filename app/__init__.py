from flask import Flask
from app.config import Config

def create_app():
    """Fábrica de la aplicación Flask (Application Factory)."""
    app = Flask(__name__)
    
    # Cargar la configuración desde la clase Config
    app.config.from_object(Config)

    # Ruta de prueba temporal para verificar que todo funciona
    @app.route("/")
    def index():
        return "¡Aplicación Flask configurada correctamente con variables de entorno!"

    return app