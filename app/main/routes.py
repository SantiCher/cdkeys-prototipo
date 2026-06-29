"""
main/routes.py
--------------
Rutas generales: la pagina de inicio (landing) y el panel principal (dashboard).
"""

from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from ..models import CodigoPromocional

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    """Pagina de inicio. Si ya esta logueado, va directo al dashboard."""
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    return render_template("index.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    """
    Panel principal (solo para usuarios logueados).
    Muestra un resumen rapido de los codigos promocionales.
    """
    codigos = CodigoPromocional.query.all()

    total = len(codigos)
    activos = sum(1 for c in codigos if c.estado == "Activo")
    total_usos = sum(c.usos_actuales for c in codigos)

    return render_template(
        "dashboard.html",
        total=total,
        activos=activos,
        total_usos=total_usos,
        codigos=codigos,
    )
