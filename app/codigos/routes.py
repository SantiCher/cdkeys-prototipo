"""
codigos/routes.py
-----------------
EL CRUD COMPLETO sobre la tabla de codigos promocionales.

CRUD = las 4 operaciones basicas de una base de datos:
  - Create (Crear)    -> ruta "nuevo"      (formulario + guardar)
  - Read   (Leer)     -> ruta "listar"     (mostrar todos)
  - Update (Actualizar)-> ruta "editar"     (formulario + actualizar)
  - Delete (Borrar)   -> ruta "eliminar"   (borrar uno)

Todas las rutas estan protegidas con @login_required: solo un usuario
logueado (el Administrador) puede gestionar los codigos. Esto conecta con
el proceso "Gestionar Codigos" del DFD de la primera entrega.
"""

from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from ..extensions import db
from ..models import CodigoPromocional

codigos_bp = Blueprint("codigos", __name__, url_prefix="/codigos")

# Opciones de plataforma (deben coincidir con las que aprendio la IA).
PLATAFORMAS = ["Twitch", "YouTube", "TikTok", "Instagram"]


# ---------------------------------------------------------------------------
# READ (Leer): listar todos los codigos
# ---------------------------------------------------------------------------
@codigos_bp.route("/")
@login_required
def listar():
    codigos = CodigoPromocional.query.order_by(CodigoPromocional.id.desc()).all()
    return render_template("codigos/listar.html", codigos=codigos)


# ---------------------------------------------------------------------------
# CREATE (Crear): formulario para un codigo nuevo + guardado
# ---------------------------------------------------------------------------
@codigos_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def nuevo():
    if request.method == "POST":
        error = _validar_formulario(request.form)
        if error:
            flash(error, "danger")
            return render_template(
                "codigos/formulario.html",
                plataformas=PLATAFORMAS,
                codigo=None,
                datos=request.form,
            )

        # Verificamos que el codigo no exista ya (debe ser unico).
        existente = CodigoPromocional.query.filter_by(
            codigo=request.form["codigo"].strip().upper()
        ).first()
        if existente:
            flash("Ya existe un codigo con ese nombre.", "danger")
            return render_template(
                "codigos/formulario.html",
                plataformas=PLATAFORMAS,
                codigo=None,
                datos=request.form,
            )

        nuevo_codigo = CodigoPromocional(
            codigo=request.form["codigo"].strip().upper(),
            creador=request.form["creador"].strip(),
            plataforma=request.form["plataforma"],
            porcentaje_descuento=float(request.form["porcentaje_descuento"]),
            porcentaje_comision=float(request.form["porcentaje_comision"]),
            fecha_inicio=datetime.strptime(request.form["fecha_inicio"], "%Y-%m-%d").date(),
            fecha_fin=datetime.strptime(request.form["fecha_fin"], "%Y-%m-%d").date(),
            limite_usos=int(request.form.get("limite_usos") or 0),
            usos_actuales=int(request.form.get("usos_actuales") or 0),
            estado=request.form.get("estado", "Activo"),
        )
        db.session.add(nuevo_codigo)
        db.session.commit()

        flash(f"Codigo '{nuevo_codigo.codigo}' creado con exito.", "success")
        return redirect(url_for("codigos.listar"))

    # GET: mostrar el formulario vacio.
    return render_template(
        "codigos/formulario.html", plataformas=PLATAFORMAS, codigo=None, datos={}
    )


# ---------------------------------------------------------------------------
# UPDATE (Actualizar): formulario con datos cargados + actualizacion
# ---------------------------------------------------------------------------
@codigos_bp.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar(id):
    codigo = CodigoPromocional.query.get_or_404(id)

    if request.method == "POST":
        error = _validar_formulario(request.form)
        if error:
            flash(error, "danger")
            return render_template(
                "codigos/formulario.html",
                plataformas=PLATAFORMAS,
                codigo=codigo,
                datos=request.form,
            )

        codigo.codigo = request.form["codigo"].strip().upper()
        codigo.creador = request.form["creador"].strip()
        codigo.plataforma = request.form["plataforma"]
        codigo.porcentaje_descuento = float(request.form["porcentaje_descuento"])
        codigo.porcentaje_comision = float(request.form["porcentaje_comision"])
        codigo.fecha_inicio = datetime.strptime(request.form["fecha_inicio"], "%Y-%m-%d").date()
        codigo.fecha_fin = datetime.strptime(request.form["fecha_fin"], "%Y-%m-%d").date()
        codigo.limite_usos = int(request.form.get("limite_usos") or 0)
        codigo.usos_actuales = int(request.form.get("usos_actuales") or 0)
        codigo.estado = request.form.get("estado", "Activo")

        db.session.commit()
        flash(f"Codigo '{codigo.codigo}' actualizado.", "success")
        return redirect(url_for("codigos.listar"))

    # GET: mostrar el formulario con los datos actuales del codigo.
    return render_template(
        "codigos/formulario.html", plataformas=PLATAFORMAS, codigo=codigo, datos={}
    )


# ---------------------------------------------------------------------------
# DELETE (Borrar): eliminar un codigo
# ---------------------------------------------------------------------------
@codigos_bp.route("/eliminar/<int:id>", methods=["POST"])
@login_required
def eliminar(id):
    codigo = CodigoPromocional.query.get_or_404(id)
    db.session.delete(codigo)
    db.session.commit()
    flash(f"Codigo '{codigo.codigo}' eliminado.", "info")
    return redirect(url_for("codigos.listar"))


# ---------------------------------------------------------------------------
# Funcion auxiliar: valida los datos del formulario.
# Devuelve un mensaje de error (texto) o None si todo esta bien.
# ---------------------------------------------------------------------------
def _validar_formulario(form):
    requeridos = ["codigo", "creador", "plataforma", "porcentaje_descuento",
                  "porcentaje_comision", "fecha_inicio", "fecha_fin"]
    for campo in requeridos:
        if not form.get(campo):
            return "Por favor completa todos los campos obligatorios."

    try:
        inicio = datetime.strptime(form["fecha_inicio"], "%Y-%m-%d").date()
        fin = datetime.strptime(form["fecha_fin"], "%Y-%m-%d").date()
    except ValueError:
        return "Las fechas tienen un formato invalido."

    if fin < inicio:
        return "La fecha de fin no puede ser anterior a la fecha de inicio."

    return None
