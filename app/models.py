"""
models.py
---------
Aqui definimos las TABLAS de la base de datos como clases de Python.
Cada clase = una tabla. Cada atributo = una columna.

Esto se conecta directo con el DER de tu primera entrega:
- La clase Usuario      -> representa al actor "Administrador".
- La clase CodigoPromocional -> es la entidad "CODIGO_PROMOCIONAL" del DER.
"""

from datetime import datetime, date
from flask_login import UserMixin
from .extensions import db, bcrypt


class Usuario(UserMixin, db.Model):
    """
    Tabla de usuarios que pueden iniciar sesion (el Administrador).

    UserMixin: le da a la clase los metodos que Flask-Login necesita
    (como is_authenticated, get_id, etc.) sin que tengamos que escribirlos.
    """
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    # IMPORTANTE: aqui NO guardamos la contrasena real, sino su version
    # encriptada (hash) generada con Bcrypt.
    password_hash = db.Column(db.String(255), nullable=False)
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password_plano):
        """Recibe la contrasena en texto plano y guarda solo su hash encriptado."""
        self.password_hash = bcrypt.generate_password_hash(password_plano).decode("utf-8")

    def check_password(self, password_plano):
        """Compara una contrasena escrita con el hash guardado. Devuelve True/False."""
        return bcrypt.check_password_hash(self.password_hash, password_plano)

    def __repr__(self):
        return f"<Usuario {self.email}>"


class CodigoPromocional(db.Model):
    """
    Tabla de codigos promocionales. Es la entidad principal del CRUD.
    Cada fila es un codigo de descuento asignado a un creador de contenido.
    """
    __tablename__ = "codigos_promocionales"

    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(50), unique=True, nullable=False)      # ej: "STREAMER10"
    creador = db.Column(db.String(100), nullable=False)                 # nombre del creador
    plataforma = db.Column(db.String(30), nullable=False)               # Twitch, YouTube, TikTok, Instagram
    porcentaje_descuento = db.Column(db.Float, nullable=False)          # ej: 10.0
    porcentaje_comision = db.Column(db.Float, nullable=False)           # ej: 5.0
    fecha_inicio = db.Column(db.Date, default=date.today)
    fecha_fin = db.Column(db.Date, nullable=False)
    limite_usos = db.Column(db.Integer, default=0)                      # 0 = sin limite
    usos_actuales = db.Column(db.Integer, default=0)
    estado = db.Column(db.String(20), default="Activo")                 # Activo / Inactivo

    @property
    def duracion_dias(self):
        """Calcula cuantos dias dura la promocion (lo usa la IA)."""
        if self.fecha_inicio and self.fecha_fin:
            return (self.fecha_fin - self.fecha_inicio).days
        return 0

    def __repr__(self):
        return f"<CodigoPromocional {self.codigo}>"
