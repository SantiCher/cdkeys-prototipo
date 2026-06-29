"""
extensions.py
-------------
Aqui creamos las "herramientas" (extensiones) que usa la app, pero todavia
SIN conectarlas a la aplicacion. Las conectamos despues, dentro de create_app().

Hacemos esto en un archivo aparte para evitar "importaciones circulares"
(un problema comun donde dos archivos se necesitan mutuamente).

Las 3 herramientas:
- db            -> maneja la base de datos (SQLAlchemy)
- bcrypt        -> encripta las contrasenas (que NO se guarden en texto plano)
- login_manager -> maneja quien esta logueado y protege paginas privadas
"""

from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager

db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()

# Si un usuario sin login intenta entrar a una pagina protegida,
# lo mandamos a la pantalla de login (la ruta "auth.login").
login_manager.login_view = "auth.login"
login_manager.login_message = "Debes iniciar sesion para acceder a esta pagina."
login_manager.login_message_category = "warning"
