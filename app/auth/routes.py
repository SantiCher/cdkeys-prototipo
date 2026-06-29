"""
auth/routes.py
--------------
Modulo de AUTENTICACION: registro, inicio de sesion y cierre de sesion.

Las contrasenas se guardan ENCRIPTADAS con Bcrypt (ver models.py).
Este modulo representa el control de acceso del actor "Administrador".
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from ..extensions import db
from ..models import Usuario

# Creamos el blueprint (un "grupo" de rutas relacionadas con auth).
auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Pantalla para crear una cuenta nueva."""
    # Si ya esta logueado, no tiene sentido registrarse: lo mandamos al inicio.
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        # Validaciones basicas.
        if not nombre or not email or not password:
            flash("Todos los campos son obligatorios.", "danger")
            return redirect(url_for("auth.register"))

        # Verificamos que el email no este ya registrado.
        if Usuario.query.filter_by(email=email).first():
            flash("Ese email ya esta registrado. Inicia sesion.", "warning")
            return redirect(url_for("auth.login"))

        # Creamos el usuario y encriptamos su contrasena.
        nuevo = Usuario(nombre=nombre, email=email)
        nuevo.set_password(password)   # <- aqui se aplica Bcrypt
        db.session.add(nuevo)
        db.session.commit()

        flash("Cuenta creada con exito. Ya puedes iniciar sesion.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Pantalla de inicio de sesion."""
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        usuario = Usuario.query.filter_by(email=email).first()

        # Verificamos que exista y que la contrasena coincida con el hash guardado.
        if usuario and usuario.check_password(password):
            login_user(usuario)
            flash(f"Bienvenido, {usuario.nombre}.", "success")
            # Si el usuario venia de una pagina protegida, lo devolvemos alli.
            siguiente = request.args.get("next")
            return redirect(siguiente or url_for("main.dashboard"))

        flash("Email o contrasena incorrectos.", "danger")
        return redirect(url_for("auth.login"))

    return render_template("auth/login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    """Cierra la sesion del usuario."""
    logout_user()
    flash("Sesion cerrada correctamente.", "info")
    return redirect(url_for("auth.login"))
