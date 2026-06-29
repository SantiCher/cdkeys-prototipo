"""
prediccion/routes.py
--------------------
Modulo de INTELIGENCIA ARTIFICIAL.

Expone una ruta donde el usuario ingresa los datos de un codigo (descuento,
comision, plataforma, duracion) y la IA le devuelve, EN TIEMPO REAL, cuantos
usos estima que tendra ese codigo.

Usa el modelo de regresion lineal entrenado con scikit-learn y guardado
con joblib (ver app/ml_model.py y ml/entrenar_modelo.py).
"""

from flask import Blueprint, render_template, request, flash
from flask_login import login_required
from ..ml_model import predecir_usos, modelo_disponible

prediccion_bp = Blueprint("prediccion", __name__, url_prefix="/prediccion")

PLATAFORMAS = ["Twitch", "YouTube", "TikTok", "Instagram"]


@prediccion_bp.route("/", methods=["GET", "POST"])
@login_required
def predecir():
    resultado = None       # aqui guardamos el numero predicho
    datos = {}             # para recordar lo que el usuario escribio

    if request.method == "POST":
        # Si el modelo no se cargo (no esta entrenado), avisamos.
        if not modelo_disponible():
            flash(
                "El modelo de IA no esta disponible. "
                "Ejecuta 'python ml/entrenar_modelo.py' para entrenarlo.",
                "danger",
            )
            return render_template(
                "prediccion/formulario.html",
                plataformas=PLATAFORMAS,
                resultado=None,
                datos=request.form,
            )

        try:
            descuento = float(request.form["porcentaje_descuento"])
            comision = float(request.form["porcentaje_comision"])
            duracion = int(request.form["duracion_dias"])
            plataforma = request.form["plataforma"]

            # Llamamos a la IA y obtenemos la prediccion.
            resultado = predecir_usos(descuento, comision, duracion, plataforma)
            datos = request.form
        except (ValueError, KeyError):
            flash("Revisa que todos los campos esten completos y sean validos.", "danger")
            datos = request.form

    return render_template(
        "prediccion/formulario.html",
        plataformas=PLATAFORMAS,
        resultado=resultado,
        datos=datos,
    )
