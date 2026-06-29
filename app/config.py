"""
config.py
---------
Aqui guardamos la CONFIGURACION de la aplicacion.

Regla de oro de seguridad: NUNCA escribir secretos (claves, contrasenas)
directamente en el codigo. En vez de eso, los leemos del archivo .env
usando os.environ.get(...).
"""

import os
from dotenv import load_dotenv

# Carga las variables del archivo .env hacia el "entorno" del sistema.
# Asi podemos leerlas con os.environ.get(...) mas abajo.
load_dotenv()

# Carpeta base del proyecto (se calcula automaticamente).
BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))


class Config:
    """Configuracion base que usa la aplicacion."""

    # Clave secreta: la usa Flask para firmar las sesiones de login.
    # Se lee del .env; si no existe, usa un valor por defecto (solo para desarrollo).
    SECRET_KEY = os.environ.get("SECRET_KEY", "clave-insegura-solo-para-desarrollo")

    # --- Base de datos ---
    # En produccion (Render) usaremos PostgreSQL: Render entrega una variable
    # llamada DATABASE_URL. En tu PC, si no existe, usamos SQLite (un archivo local).
    database_url = os.environ.get("DATABASE_URL")

    if database_url:
        # Render a veces entrega la URL empezando con "postgres://", pero
        # SQLAlchemy moderno necesita "postgresql://". Hacemos el ajuste.
        if database_url.startswith("postgres://"):
            database_url = database_url.replace("postgres://", "postgresql://", 1)
        SQLALCHEMY_DATABASE_URI = database_url
    else:
        # Base de datos local en un archivo llamado cdkeys.db
        SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "cdkeys.db")

    # Desactiva un sistema de avisos de SQLAlchemy que no necesitamos.
    SQLALCHEMY_TRACK_MODIFICATIONS = False
