# CDKeys - Sistema de Gestion de Codigos Promocionales (SGCP)

**Segunda Entrega - Analisis y Metodologia de Sistemas**

Prototipo funcional CRUD que implementa el sistema documentado en la primera entrega (SRS, DFD, DER y Casos de Uso). Permite a un administrador gestionar codigos promocionales para creadores de contenido (streamers), e incluye un modelo de Inteligencia Artificial que predice cuantos usos tendra un codigo antes de crearlo.

---

## Tabla de contenidos

1. [Tecnologias usadas](#tecnologias-usadas)
2. [Funcionalidades](#funcionalidades)
3. [Trazabilidad con la primera entrega](#trazabilidad-con-la-primera-entrega)
4. [Estructura del proyecto](#estructura-del-proyecto)
5. [Como ejecutar el proyecto localmente](#como-ejecutar-el-proyecto-localmente)
6. [El modelo de Inteligencia Artificial](#el-modelo-de-inteligencia-artificial)
7. [Despliegue en Render](#despliegue-en-render)
8. [Variables de entorno](#variables-de-entorno)

---

## Tecnologias usadas

| Categoria | Tecnologia |
|-----------|------------|
| Lenguaje | Python 3 |
| Framework web | Flask (con patron App Factory + Blueprints) |
| Base de datos | SQLite (local) / PostgreSQL (produccion) |
| ORM | Flask-SQLAlchemy |
| Autenticacion | Flask-Login + Flask-Bcrypt (contrasenas encriptadas) |
| Plantillas | Jinja2 |
| Inteligencia Artificial | scikit-learn (Regresion Lineal) |
| Persistencia del modelo | joblib |
| Servidor de produccion | Gunicorn |
| Despliegue | Render.com |

---

## Funcionalidades

- **Autenticacion segura**: registro e inicio de sesion con contrasenas encriptadas usando Bcrypt (nunca se guardan en texto plano).
- **CRUD completo de codigos promocionales**: Crear, Leer, Actualizar y Eliminar.
- **Prediccion con IA**: antes de crear un codigo, el sistema predice cuantos usos tendra segun el descuento, comision, duracion y plataforma.
- **Rutas protegidas**: solo usuarios logueados pueden gestionar codigos.
- **Interfaz web**: pantallas hechas con Jinja2 y CSS propio.

---

## Trazabilidad con la primera entrega

Este prototipo implementa directamente los modelos documentados en la primera entrega:

| Primera entrega (documentacion) | Segunda entrega (codigo) |
|---------------------------------|--------------------------|
| Entidad `CODIGO_PROMOCIONAL` del DER | Modelo `CodigoPromocional` en `app/models.py` |
| Caso de Uso CU-04 "Crear Codigo Promocional" | Ruta `/codigos/nuevo` |
| Proceso 2.0 "Gestionar Codigos" del DFD | Blueprint `codigos` (CRUD completo) |
| Actor "Administrador" | Modelo `Usuario` + sistema de login |
| Atributo `usos_actuales` | Variable que la IA aprende a predecir |

---

## Estructura del proyecto

```
cdkeys-prototipo/
├── run.py                  # Punto de entrada (enciende la app)
├── requirements.txt        # Dependencias
├── render.yaml             # Configuracion de despliegue en Render
├── .env.example            # Ejemplo de variables de entorno
├── .gitignore              # Archivos que NO se suben a GitHub
│
├── ml/
│   ├── entrenar_modelo.py  # Entrena la IA y la guarda con joblib
│   └── modelo_usos.joblib  # Modelo entrenado (se genera al entrenar)
│
└── app/
    ├── __init__.py         # App Factory (create_app)
    ├── config.py           # Configuracion (lee del .env)
    ├── extensions.py       # db, bcrypt, login_manager
    ├── models.py           # Tablas: Usuario y CodigoPromocional
    ├── ml_model.py         # Carga el modelo y hace predicciones
    │
    ├── auth/               # Blueprint: login y registro
    ├── codigos/            # Blueprint: CRUD de codigos
    ├── prediccion/         # Blueprint: prediccion con IA
    ├── main/               # Blueprint: inicio y dashboard
    │
    ├── templates/          # Plantillas HTML (Jinja2)
    └── static/css/         # Estilos
```

---

## Como ejecutar el proyecto localmente

### Paso 1: Clonar el repositorio
```bash
git clone <URL-DE-TU-REPOSITORIO>
cd cdkeys-prototipo
```

### Paso 2: Crear el entorno virtual
Un entorno virtual (venv) es una "caja" aislada donde se instalan las librerias del proyecto, sin mezclarlas con las del resto del sistema.

```bash
# Crear el entorno virtual
python -m venv venv

# Activarlo en Windows
venv\Scripts\activate

# Activarlo en Mac/Linux
source venv/bin/activate
```

### Paso 3: Instalar las dependencias
```bash
pip install -r requirements.txt
```

### Paso 4: Crear el archivo .env
Copia el archivo de ejemplo y renombralo a `.env`:
```bash
cp .env.example .env
```

### Paso 5: Entrenar el modelo de IA
```bash
python ml/entrenar_modelo.py
```

### Paso 6: Ejecutar la aplicacion
```bash
python run.py
```

Abrir el navegador en: **http://127.0.0.1:5000**

---

## El modelo de Inteligencia Artificial

El sistema usa una **Regresion Lineal** (scikit-learn) que predice el numero de usos que tendra un codigo promocional.

- **Variables de entrada (lo que el modelo analiza):**
  - Porcentaje de descuento
  - Porcentaje de comision
  - Duracion del codigo (en dias)
  - Plataforma (YouTube, Twitch, TikTok, Instagram)

- **Variable de salida (lo que predice):**
  - Numero estimado de usos

El modelo se entrena en `ml/entrenar_modelo.py` con datos de ejemplo realistas y se guarda en un archivo `modelo_usos.joblib`. La aplicacion lo carga una sola vez al arrancar (en `app/ml_model.py`) y lo reutiliza para cada prediccion.

---

## Despliegue en Render

El proyecto incluye un archivo `render.yaml` que automatiza el despliegue.

### Pasos:
1. Subir el proyecto a un repositorio de GitHub.
2. Entrar a [render.com](https://render.com) y crear una cuenta (gratis).
3. Click en **New > Blueprint** y conectar el repositorio de GitHub.
4. Render leera `render.yaml` automaticamente y creara:
   - El servicio web (la app Flask con Gunicorn)
   - Una base de datos PostgreSQL gratuita
5. Render instala dependencias, entrena el modelo y arranca la app.
6. Al terminar, Render entrega una URL publica (ej: `https://cdkeys-prototipo.onrender.com`).

---

## Variables de entorno

| Variable | Descripcion | Ejemplo |
|----------|-------------|---------|
| `SECRET_KEY` | Clave para firmar las sesiones de login | `una-clave-larga-y-secreta` |
| `DATABASE_URL` | Conexion a la base de datos (la da Render) | `postgresql://...` |
| `FLASK_ENV` | Entorno de ejecucion | `development` o `production` |

> **Importante:** el archivo `.env` real NUNCA se sube a GitHub (esta en `.gitignore`). Solo se sube `.env.example` como referencia.

---

## Autor

Proyecto academico para la materia Analisis y Metodologia de Sistemas.
