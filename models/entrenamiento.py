import math
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    accuracy_score,
    f1_score,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline


def preparar_datos(df: pd.DataFrame, columnas_x: List[str], columna_y: str, porcentaje_prueba: float, semilla: int) -> Tuple[Optional[Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]], Optional[str]]:
    try:
        porcentaje = float(porcentaje_prueba)
        if porcentaje < 5 or porcentaje > 50:
            return None, "El porcentaje de prueba debe estar entre 5 y 50"
        columnas_limpiar = list(columnas_x)
        columnas_limpiar.append(columna_y)
        df_limpio = df.dropna(subset=columnas_limpiar)
        X = df_limpio[columnas_x]
        y = df_limpio[columna_y]
        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=porcentaje / 100,
            random_state=semilla,
        )
        return (X_train, X_test, y_train, y_test), None
    except KeyError:
        return None, "Error: alguna columna seleccionada no existe en el dataset"
    except ValueError:
        return None, "Error al dividir los datos de entrenamiento y prueba"
    except Exception:
        return None, "Error al preparar los datos"


def validar_objetivo(y: pd.Series, tipo_modelo: str) -> Tuple[Optional[bool], Optional[str]]:
    try:
        if tipo_modelo == "lineal":
            if not pd.api.types.is_numeric_dtype(y):
                return None, "Para Regresión Lineal la variable objetivo debe ser numérica"
            return True, None
        clases = y.dropna().unique()
        if len(clases) < 2:
            return None, "Para Regresión Logística la variable objetivo debe tener al menos 2 clases"
        if pd.api.types.is_numeric_dtype(y) and len(clases) > 20:
            return None, "La variable objetivo tiene demasiados valores distintos, use Regresión Lineal"
        return True, None
    except (ValueError, KeyError):
        return None, "Error al validar la variable objetivo"
    except Exception:
        return None, "Error al validar la variable objetivo"


def crear_pipeline(preprocesador: ColumnTransformer, tipo_modelo: str) -> Tuple[Optional[Pipeline], Optional[str]]:
    try:
        if tipo_modelo == "logistica":
            modelo = LogisticRegression(max_iter=1000)
        else:
            modelo = LinearRegression()
        pipeline = Pipeline([
            ("preprocesador", preprocesador),
            ("modelo", modelo),
        ])
        return pipeline, None
    except ValueError:
        return None, "Error al crear el pipeline"
    except Exception:
        return None, "Error al crear el pipeline"


def evaluar_regresion(pipeline: Pipeline, X_test: pd.DataFrame, y_test: pd.Series) -> Tuple[Optional[Dict[str, object]], Optional[str]]:
    try:
        y_pred = pipeline.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        rmse = math.sqrt(mse)
        r2 = r2_score(y_test, y_pred)
        carpeta = Path("static") / "graficas"
        carpeta.mkdir(parents=True, exist_ok=True)
        fecha = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        ruta = carpeta / f"regresion_{fecha}.png"
        plt.figure()
        plt.scatter(y_test, y_pred)
        minimo = min(y_test.min(), y_pred.min())
        maximo = max(y_test.max(), y_pred.max())
        plt.plot([minimo, maximo], [minimo, maximo], color="red")
        plt.xlabel("Valores reales")
        plt.ylabel("Valores predichos")
        plt.title("Valores reales vs. predichos")
        plt.savefig(ruta)
        plt.close()
        resultado = {
            "mse": mse,
            "rmse": rmse,
            "r2": r2,
            "grafica": ruta.as_posix(),
        }
        return resultado, None
    except (ValueError, TypeError):
        return None, "Error al evaluar el modelo de regresión"
    except Exception:
        return None, "Error al evaluar el modelo de regresión"


def evaluar_clasificacion(pipeline: Pipeline, X_test: pd.DataFrame, y_test: pd.Series) -> Tuple[Optional[Dict[str, object]], Optional[str]]:
    try:
        y_pred = pipeline.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average="weighted", zero_division=0)
        recall = recall_score(y_test, y_pred, average="weighted", zero_division=0)
        f1 = f1_score(y_test, y_pred, average="weighted", zero_division=0)
        carpeta = Path("static") / "graficas"
        carpeta.mkdir(parents=True, exist_ok=True)
        fecha = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        ruta = carpeta / f"matriz_confusion_{fecha}.png"
        ConfusionMatrixDisplay.from_predictions(y_test, y_pred)
        plt.savefig(ruta)
        plt.close()
        resultado = {
            "accuracy": accuracy,
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "grafica": ruta.as_posix(),
        }
        return resultado, None
    except (ValueError, TypeError):
        return None, "Error al evaluar el modelo de clasificación"
    except Exception:
        return None, "Error al evaluar el modelo de clasificación"


def guardar_pipeline(pipeline: Pipeline) -> Tuple[Optional[str], Optional[str]]:
    try:
        carpeta = Path("static") / "modelos"
        carpeta.mkdir(parents=True, exist_ok=True)
        fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
        ruta = carpeta / f"modelo_{fecha}.pkl"
        joblib.dump(pipeline, ruta)
        return ruta.as_posix(), None
    except (OSError, ValueError):
        return None, "Error al guardar el modelo"
    except Exception:
        return None, "Error al guardar el modelo"
