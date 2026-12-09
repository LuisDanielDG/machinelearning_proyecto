from typing import List, Optional, Tuple

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression, LogisticRegression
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
