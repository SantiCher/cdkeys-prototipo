"""
entrenar_modelo.py
------------------
Este script ENTRENA la Inteligencia Artificial (un modelo de Regresion Lineal)
y la guarda en un archivo (.joblib) para que la app la pueda usar despues.

Idea simple:
1. Generamos datos de ejemplo de codigos promocionales viejos y cuantos usos tuvieron.
2. La IA "estudia" esos datos y aprende el patron.
3. Guardamos la IA entrenada en un archivo.

Que predice: el NUMERO DE USOS esperados de un codigo, en base a:
  - porcentaje de descuento
  - porcentaje de comision
  - plataforma (Twitch, YouTube, TikTok, Instagram)
  - duracion en dias

Como ejecutarlo:  python ml/entrenar_modelo.py
"""

import os
import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LinearRegression
import joblib

# Hace que los numeros "aleatorios" sean siempre los mismos (resultados repetibles).
np.random.seed(42)


def generar_datos(n=600):
    """
    Crea una tabla de datos de ejemplo (simula codigos historicos).
    En un caso real, estos datos saldrian de la base de datos.
    """
    plataformas = ["Twitch", "YouTube", "TikTok", "Instagram"]

    # Cada plataforma tiene un "peso" distinto: unas generan mas usos que otras.
    peso_plataforma = {"Twitch": 90, "YouTube": 110, "TikTok": 70, "Instagram": 50}

    descuento = np.random.uniform(5, 40, n)        # entre 5% y 40%
    comision = np.random.uniform(2, 20, n)         # entre 2% y 20%
    duracion = np.random.randint(7, 90, n)         # entre 7 y 90 dias
    plataforma = np.random.choice(plataformas, n)

    # Formula "real" (inventada) que la IA va a intentar aprender:
    # mas descuento, mas comision y mas duracion -> mas usos.
    usos = (
        descuento * 4.5
        + comision * 2.0
        + duracion * 1.2
        + np.array([peso_plataforma[p] for p in plataforma])
        + np.random.normal(0, 15, n)   # un poco de "ruido" aleatorio para realismo
    )
    usos = np.clip(usos, 0, None).round()  # nunca menos de 0 usos

    return pd.DataFrame({
        "porcentaje_descuento": descuento,
        "porcentaje_comision": comision,
        "duracion_dias": duracion,
        "plataforma": plataforma,
        "usos": usos,
    })


def entrenar():
    print("Generando datos de ejemplo...")
    datos = generar_datos()

    # X = lo que la IA usa para predecir.  y = lo que queremos predecir (usos).
    X = datos[["porcentaje_descuento", "porcentaje_comision", "duracion_dias", "plataforma"]]
    y = datos["usos"]

    # La columna "plataforma" es texto, hay que convertirla a numeros (one-hot encoding).
    # Las demas columnas ya son numericas y pasan tal cual.
    preprocesador = ColumnTransformer(
        transformers=[
            ("plataforma", OneHotEncoder(handle_unknown="ignore"), ["plataforma"]),
        ],
        remainder="passthrough",
    )

    # Pipeline = "linea de montaje": primero transforma los datos, luego entrena.
    modelo = Pipeline(steps=[
        ("preprocesador", preprocesador),
        ("regresion", LinearRegression()),
    ])

    print("Entrenando el modelo de Regresion Lineal...")
    modelo.fit(X, y)

    # Mostramos que tan bien aprendio (R2: 1.0 = perfecto).
    score = modelo.score(X, y)
    print(f"Precision del modelo (R2): {score:.3f}")

    # Guardamos el modelo entrenado en un archivo .joblib (serializacion).
    ruta_salida = os.path.join(os.path.dirname(__file__), "modelo_usos.joblib")
    joblib.dump(modelo, ruta_salida)
    print(f"Modelo guardado en: {ruta_salida}")


if __name__ == "__main__":
    entrenar()
