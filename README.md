# Proyecto de aprendizaje automático

Aplicación web con Python 3.12 y web.py para cargar datos CSV, explorarlos, preprocesarlos, entrenar modelos de regresión lineal o logística y hacer predicciones. Usa la estructura MVC: `models/`, `views/` y `controllers/`.

## Instalación y ejecución

Desde la carpeta del proyecto, en PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Abre http://localhost:8080/ en el navegador. Actualmente muestra `Hola` para comprobar que web.py funciona. Para detener el servidor, pulsa `Ctrl+C`.

## Etapas del proyecto

1. Cargar: subir un archivo CSV.
2. Explorar: consultar estadísticas y los primeros registros.
3. Preprocesar: seleccionar variables, escalar datos y codificar categorías.
4. Entrenar: ajustar el modelo, evaluar sus métricas y guardarlo.
5. Predecir: ingresar datos y obtener una predicción.
