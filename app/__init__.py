"""
app/__init__.py  ->  EL APP FACTORY
-----------------------------------
Una "fabrica de aplicaciones": la funcion create_app() arma la app paso a paso
y la devuelve lista para usar. Esto es una buena practica profesional porque
mantiene el codigo ordenado y permite crecer sin desorden.

Pasos que hace:
1. Crea la app de Flask.
2. Le carga la configuracion (config.py).
3. Conecta las herramientas (base de datos, bcrypt, login).
4. Registra los "blueprints" (cada modulo: auth, codigos, prediccion, main).
5. Crea las tablas de la base de datos si no existen.
"""

from flask import Flask
from .config import Config
from .extensions import db, bcrypt, login_manager


def create_app(config_class=Config):
    # 1. Creamos la aplicacion Flask.
    app = Flask(__name__)

    # 2. Cargamos la configuracion (secretos, base de datos, etc.).
    app.config.from_object(config_class)

    # 3. Conectamos las herramientas a esta app.
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    # --- user_loader ---
    # Flask-Login necesita saber como buscar un usuario por su id.
    # Importamos el modelo aqui adentro para evitar importaciones circulares.
    from .models import Usuario

    @login_manager.user_loader
    def load_user(user_id):
        return Usuario.query.get(int(user_id))

    # 4. Registramos los blueprints (los modulos de la app).
    from .main.routes import main_bp
    from .auth.routes import auth_bp
    from .codigos.routes import codigos_bp
    from .prediccion.routes import prediccion_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(codigos_bp)
    app.register_blueprint(prediccion_bp)

    # 5. Creamos las tablas en la base de datos si todavia no existen.
    with app.app_context():
        db.create_all()

    return app
