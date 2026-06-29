"""
ml_model.py
-----------
Este archivo CARGA la IA ya entrenada (el archivo .joblib) y ofrece una
funcion simple para hacer predicciones desde el resto de la aplicacion.

El modelo se carga UNA SOLA VEZ cuando arranca la app (no en cada prediccion),
para que sea rapido.
"""

import os
import joblib
import pandas as pd

# Ruta al archivo del modelo entrenado (esta en la carpeta ml/).
RUTA_MODELO = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "ml", "modelo_usos.joblib"
)

# Intentamos cargar el modelo al iniciar.
# Si el archivo no existe todavia (no se entreno), dejamos _modelo en None.
try:
    _modelo = joblib.load(RUTA_MODELO)
except FileNotFoundError:
    _modelo = None


def modelo_disponible():
    """Devuelve True si el modelo se cargo correctamente."""
    return _modelo is not None


def predecir_usos(porcentaje_descuento, porcentaje_comision, duracion_dias, plataforma):
    """
    Recibe los datos de un codigo y devuelve el numero de usos que la IA predice.

    Devuelve un entero (numero de usos estimado). Nunca devuelve menos de 0.
    """
    if _modelo is None:
        raise RuntimeError(
            "El modelo de IA no esta entrenado. Ejecuta: python ml/entrenar_modelo.py"
        )

    # Armamos los datos de entrada con el MISMO formato con el que se entreno.
    entrada = pd.DataFrame([{
        "porcentaje_descuento": float(porcentaje_descuento),
        "porcentaje_comision": float(porcentaje_comision),
        "duracion_dias": int(duracion_dias),
        "plataforma": plataforma,
    }])

    prediccion = _modelo.predict(entrada)[0]
    return max(0, int(round(prediccion)))
