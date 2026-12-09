# AGENTS.md — Proyecto Final de Fundamentos de IA

Aplicación web con patrón **MVC** en **Python 3.12 + web.py** para: cargar un CSV, explorarlo, pre-procesarlo, entrenar un modelo supervisado (Regresión Lineal o Regresión Logística), guardarlo en `.pkl` y hacer predicciones con él.

Es un proyecto escolar. **Lo importante es que funcione y cumpla el PDF de requerimientos.** No se busca elegancia, ni diseño bonito, ni código avanzado.

## 1. Estilo de código (MUY IMPORTANTE)

El código debe verse como el de un estudiante principiante, parecido al script de clase (`casas.csv`, `LinearRegression`, `train_test_split`, `mean_squared_error`, `r2_score`, `joblib`):

- Código **lineal, corto y fácil de leer**. Funciones pequeñas, una cosa por función.
- Nombres en **español** y descriptivos para lo propio (`ruta_csv`, `columnas_x`, `escalador`), y los nombres clásicos de ML como en clase: `df`, `X`, `y`, `X_train`, `X_test`, `y_train`, `y_test`, `modelo`, `y_pred`, `mse`, `rmse`, `r2`.
- RMSE con `math.sqrt(mse)`, como en clase.
- f-strings. pandas y scikit-learn de forma básica y directa.
- **Sin comentarios y sin docstrings** (el PDF no pide documentación).
- **Tipado simple** con el módulo `typing` en parámetros y valor de retorno de las funciones (`Optional`, `List`, `Dict`, `Tuple`). No anotar variables sueltas.
- **`try/except` en cada módulo** donde se lea un archivo, se use pandas o sklearn, o se reciba entrada del usuario. Capturar los errores comunes (`pd.errors.EmptyDataError`, `UnicodeDecodeError`, `ValueError`, `KeyError`) y al final `Exception`.
- Las funciones de la carpeta `modelo/` **no lanzan errores hacia afuera**: devuelven una tupla `(resultado, error)` donde `error` es `None` si todo salió bien, o un texto en español si falló.
- **Evitar**: decoradores, lambdas, comprensiones anidadas, generadores, dataclasses, herencia, async, patrones de diseño, librerías extra, abstracciones "por si acaso". Si algo se puede hacer con un `for` simple, usa el `for`.
- Funciones y archivos cortos. Si un archivo pasa de ~120 líneas, divídelo por responsabilidad.

## 2. Stack (RTT01)

- Python 3.12, **web.py** (microframework), pandas, numpy, scikit-learn, joblib, matplotlib (se puede usar seaborn como en clase).
- Frontend: HTML5 semántico + CSS3. Plantillas con `web.template.render` y plantilla maestra `template.html`.
- No usar Flask, Django, JavaScript con frameworks ni librerías de interfaz.

## 3. Estructura de carpetas

```
app.py
requirements.txt
README.md
.gitignore
controladores/
    cargar_csv.py
    explorar_datos.py
    preprocesar.py
    entrenar.py
    predecir.py
modelo/
    dataset.py
    preprocesamiento.py
    entrenamiento.py
    prediccion.py
    etapas.py
vistas/
    template.html
    cargar_csv.html
    explorar_datos.html
    preprocesar.html
    entrenar.html
    predecir.html
static/
    css/estilos.css
    csv/          (datasets subidos)
    modelos/      (.pkl de transformador y modelo)
    graficas/     (PNG generados)
sessions/         (sesiones de web.py)
datos_prueba/     (CSV para probar)
pruebas/          (scripts de prueba simples)
```

- **Modelo (M)**: lógica de datos y de ML en `modelo/`. No conoce web.py.
- **Vista (V)**: solo HTML con lo mínimo de lógica (`$for`, `$if`) en `vistas/`.
- **Controlador (C)**: clases de web.py en `controladores/`, una por responsabilidad. Reciben la petición, llaman al modelo y renderizan la vista. No contienen lógica de pandas/sklearn pesada.
- Las carpetas `static/csv`, `static/modelos`, `static/graficas` y `sessions` se mantienen en git con un archivo `.gitkeep`; su contenido se ignora en `.gitignore`.

## 4. Rutas

| Ruta | Controlador | Notas |
|---|---|---|
| `/` | redirige | a `/cargar_csv` |
| `/cargar_csv` | `cargar_csv.py` | RF01 |
| `/explorar_datos` | `explorar_datos.py` | RF02, RF03 |
| `/preprocesar` | `preprocesar.py` | RF04 |
| `/entrenar` | `entrenar.py` | RF05, RF06 |
| `/predecir` | `predecir.py` | RF07 |

## 5. Estado de la sesión (RNT01)

Se usa `web.session.Session` con `DiskStore('sessions')`, accesible en los controladores con `web.ctx.session` (se asigna con un `loadhook` en `app.py`). Hay que usar el patrón de `web.config._session` para que el modo debug/reloader no cree la sesión dos veces.

> Nota: el PDF dice que el estado debe "persistir en un dataset"; es un error de redacción y aquí se interpreta como **sesión de trabajo**.

Claves de la sesión:

| Clave | Contenido |
|---|---|
| `ruta_csv` | ruta del CSV activo en `static/csv/` |
| `codificacion` | `utf-8` o `latin-1`, la que funcionó al leer |
| `columnas_x` | lista de variables predictoras |
| `columna_y` | variable objetivo |
| `escalador` | `estandar` o `minmax` |
| `columnas_numericas` | subconjunto numérico de `columnas_x` |
| `columnas_categoricas` | subconjunto categórico de `columnas_x` |
| `categorias` | diccionario columna → lista de valores conocidos |
| `ruta_transformador` | `.pkl` del `ColumnTransformer` en `static/modelos/` |
| `ruta_modelo` | `.pkl` del `Pipeline` entrenado |
| `tipo_modelo` | `lineal` o `logistica` |
| `mensaje` | aviso de una sola vez (se muestra y se borra) |

Al subir un CSV nuevo se **reinicia todo** menos `mensaje`.

### Secuencialidad
- `explorar_datos` y `preprocesar` requieren `ruta_csv`.
- `entrenar` requiere `columnas_x`, `columna_y` y transformador guardado.
- `predecir` requiere `ruta_modelo`.
- Si falta algo, se redirige a la etapa anterior con un `mensaje` claro. La lógica va en `modelo/etapas.py` (una función simple que devuelve la ruta destino o `None`).

## 6. Requerimientos por módulo

### RF01 — Cargar CSV
- Formulario `enctype="multipart/form-data"` con `<input type="file" accept=".csv">` y botón **"Cargar Dataset"**.
- Valida extensión `.csv` y que `pandas.read_csv()` lo lea. Intenta **UTF-8** y si falla **Latin-1** (RNT02). Cualquier otra cosa: error.
- Guarda en `static/csv/` con nombre único: `AAAAMMDD_HHMMSS_nombre.csv` (solo el nombre base, sin rutas del usuario).
- Si todo bien: guarda en sesión y redirige a `/explorar_datos`.
- Error (archivo vacío, corrupto, no CSV): se queda en la vista y muestra exactamente:
  **"Error al leer el archivo CSV. Verifique el formato y la codificación"**

### RF02 — Estadística descriptiva
Tabla con, por cada columna: tipo de dato, no nulos, media, desviación estándar, mínimo, máximo y moda. Para columnas no numéricas, media/desv/mín/máx se muestran como `-`. Además, gráficas exploratorias simples (histograma por columna numérica, máximo 6) guardadas en `static/graficas/`.

### RF03 — Primeros 5 registros
En la misma vista, tabla HTML con `df.head(5)` y todos los encabezados.

### RF04 — Pre-procesamiento
- Formulario: checkboxes de columnas para **X**, select para **y**, radio de escalado: **Estándar (StandardScaler, μ=0, σ=1)** o **Min-Max (MinMaxScaler, [0,1])**.
- Las columnas numéricas de X se escalan; las categóricas (texto/bool) se codifican con `OneHotEncoder(handle_unknown="ignore", sparse_output=False)`.
- Limpieza simple: se eliminan filas con nulos en las columnas elegidas (se avisa cuántas).
- Se construye un `ColumnTransformer`, se ajusta para mostrar una vista previa de los primeros 5 registros transformados, se guarda con `joblib` en `static/modelos/` y se guarda la configuración en la sesión.
- Error exacto si falta X o y:
  **"Debe seleccionar al menos una variable independiente (X) y una variable objetivo (y)"**
- También error si `y` está dentro de `X`.

### RF05 — Selección de algoritmo
Select agrupado: **Regresión → Regresión Lineal** (`LinearRegression`) y **Clasificación → Regresión Logística** (`LogisticRegression`). Campo de porcentaje de prueba (ej. 20, entre 5 y 50) y campo de semilla (ej. 123).
Validaciones:
- Lineal exige `y` numérica.
- Logística exige `y` con al menos 2 clases; si `y` es numérica con más de 20 valores distintos se rechaza con un mensaje que sugiera Regresión Lineal.

### RF06 — Entrenamiento
- `train_test_split(X, y, test_size=..., random_state=...)` sobre los datos **sin transformar**.
- Se arma **un solo `Pipeline`** con dos pasos de nombres fijos: `"preprocesador"` (un `ColumnTransformer` nuevo con la misma configuración) y `"modelo"`. Se ajusta con `X_train, y_train`. Así el escalador solo aprende del entrenamiento y las predicciones reciben la misma transformación (RNT03).
- Métricas:
  - Lineal: MSE, RMSE, R² + gráfica de reales vs. predichos.
  - Logística: Accuracy, Precision, Recall, F1 (promedio `weighted`, `zero_division=0`) + matriz de confusión (`ConfusionMatrixDisplay`).
- Guarda el Pipeline con `joblib.dump()` en `static/modelos/` y muestra:
  **"Modelo entrenado y guardado exitosamente"** + enlace a `/predecir` + enlace para **descargar el `.pkl`** (`/static/modelos/<archivo>.pkl`).

### RF07 — Predicción
- Carga el Pipeline con `joblib.load()`.
- Formulario dinámico con un campo por cada variable de `columnas_x`: `<input type="number" step="any">` para numéricas y `<select>` con `categorias` para categóricas.
- Al enviar: arma un `DataFrame` de una fila con las columnas en el mismo orden, convierte numéricas con `float()`, llama a `predict()` (y a `predict_proba()` si es logística).
- Muestra el resultado de forma destacada: valor estimado, o clase predicha con su probabilidad (y la probabilidad de cada clase).
- Campos vacíos o no numéricos: mensaje de error y se conserva la vista.

## 7. Interfaz (simple)

- HTML5 semántico: `header`, `nav`, `main`, `section`, `footer`, `form` con `label`, `fieldset`/`legend`, `table` con `thead`/`tbody`.
- Plantilla maestra `template.html` con navegación entre las 5 etapas (Cargar, Explorar, Preprocesar, Entrenar, Predecir) y zona de mensajes.
- CSS en `static/css/estilos.css`: fondo blanco, texto negro/gris oscuro, **un solo color de acento** (azul simple) para enlaces y botones, tablas con bordes finos, errores en rojo y éxito en verde.
- **Prohibido**: gradientes, sombras, bordes redondeados, animaciones, fuentes externas, íconos, frameworks CSS.
- Responsivo mínimo: `<meta name="viewport">`, contenedor con `max-width`, tablas dentro de un `div` con `overflow-x: auto`, formularios que se apilan en pantallas chicas.

## 8. Trampas conocidas (léelas antes de programar)

**web.py**
- En las plantillas, la primera línea es `$def with (...)`. Para imprimir HTML sin escapar se usa `$:`; para imprimir texto escapado, `$`. Un `$` literal se escribe `$$`.
- Plantilla maestra: `web.template.render("vistas", base="template")`; `template.html` empieza con `$def with (content)` y pone `$:content`.
- Archivos subidos: `web.input(archivo={})` → `archivo.filename` y `archivo.value`. Listas de checkboxes: `web.input(columnas_x=[])`.
- Redirigir: `raise web.seeother("/ruta")`.
- Sesión en modo debug: crear la sesión solo si `web.config.get("_session")` es `None`.
- Verifica pronto que `import web` funcione en Python 3.12; si falla, reporta el error exacto en lugar de cambiar de framework.

**matplotlib**
- Antes de importar `pyplot`: `import matplotlib` y `matplotlib.use("Agg")`. Siempre `plt.savefig(...)` y luego `plt.close()`.
- Guardar las gráficas con nombre único (timestamp) para que el navegador no use una imagen vieja.

**scikit-learn**
- Usar `sparse_output=False` en `OneHotEncoder`.
- Para los nombres de columnas transformadas usar `get_feature_names_out()`.
- Si `LogisticRegression` falla porque el entrenamiento quedó con una sola clase, capturar el error y mostrar un mensaje claro (cambiar semilla o porcentaje).

## 9. Comandos

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py                    # http://localhost:8080
python pruebas/probar_modelo.py  # prueba el .pkl fuera del servidor
```

## 10. Datos de prueba

En `datos_prueba/`:
- `casas.csv` (el de clase: `metros_cuadrados`, `precio`) → regresión simple. Con 20% de prueba y semilla 123, MSE, RMSE y R² deben **coincidir con el script de clase**.
- Un CSV con variables categóricas y un objetivo de dos clases → clasificación.
- Un CSV de regresión con una variable categórica → prueba de `OneHotEncoder`.

## 11. Qué NO hacer

- No agregar funciones que el PDF no pide (login, base de datos, APIs, otros algoritmos).
- No cambiar los mensajes exactos del PDF.
- No usar `print` de depuración en el código final.
- No meter lógica de pandas/sklearn en los controladores ni HTML en el modelo.
- No dejar rutas de archivos fijas en el código (usar la sesión).
- No subir al repositorio CSV ni `.pkl` generados, ni la carpeta `sessions/`.
- No embellecer la interfaz: simple y funcional.

## 12. Entrega

Además de la app se entrega un **reporte** (portada, objetivo, desarrollo con código y capturas, conclusiones personales y enlace a video en YouTube "No listado"). Los pasos están en `PLAN_COMMITS.md`, última etapa.