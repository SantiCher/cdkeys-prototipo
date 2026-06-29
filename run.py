"""
run.py
------
Este es el "interruptor" que enciende la aplicacion.

- En tu computadora: ejecutas `python run.py` y arranca el servidor local.
- En Render (produccion): se usa el comando `gunicorn run:app`,
  donde `run` es este archivo y `app` es la variable que creamos abajo.

Usamos el patron "App Factory": en vez de crear la app directamente aqui,
llamamos a la funcion create_app() que vive en app/__init__.py.
Esto hace el proyecto mas ordenado y escalable.
"""

from app import create_app

# create_app() arma toda la aplicacion y nos la devuelve.
app = create_app()

if __name__ == "__main__":
    # Esto solo se ejecuta cuando corres "python run.py" en tu PC.
    # debug=True muestra errores detallados mientras desarrollas.
    app.run(debug=True)
