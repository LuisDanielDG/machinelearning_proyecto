from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder, StandardScaler


def separar_columnas(df: pd.DataFrame, columnas_x: List[str]) -> Tuple[Optional[List[str]], Optional[List[str]], Optional[str]]:
    try:
        columnas_numericas = []
        columnas_categoricas = []
        for columna in columnas_x:
            datos = df[columna]
            if pd.api.types.is_bool_dtype(datos):
                columnas_categoricas.append(columna)
            elif pd.api.types.is_numeric_dtype(datos):
                columnas_numericas.append(columna)
            else:
                columnas_categoricas.append(columna)
        return columnas_numericas, columnas_categoricas, None
    except KeyError:
        return None, None, "Error: alguna columna seleccionada no existe en el dataset"
    except Exception:
        return None, None, "Error al separar las columnas numéricas y categóricas"


def obtener_categorias(df: pd.DataFrame, columnas_categoricas: List[str]) -> Tuple[Optional[Dict[str, List[str]]], Optional[str]]:
    try:
        categorias = {}
        for columna in columnas_categoricas:
            valores = df[columna].dropna().astype(str).unique().tolist()
            valores_ordenados = sorted(valores)
            categorias[columna] = valores_ordenados
        return categorias, None
    except KeyError:
        return None, "Error: alguna columna categórica no existe en el dataset"
    except Exception:
        return None, "Error al obtener las categorías"


def construir_preprocesador(columnas_numericas: List[str], columnas_categoricas: List[str], escalador: str) -> Tuple[Optional[ColumnTransformer], Optional[str]]:
    try:
        transformadores = []
        if columnas_numericas:
            if escalador == "minmax":
                escalador_objeto = MinMaxScaler()
            else:
                escalador_objeto = StandardScaler()
            transformadores.append(("numericas", escalador_objeto, columnas_numericas))
        if columnas_categoricas:
            codificador = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
            transformadores.append(("categoricas", codificador, columnas_categoricas))
        preprocesador = ColumnTransformer(transformers=transformadores)
        return preprocesador, None
    except ValueError:
        return None, "Error al construir el preprocesador"
    except Exception:
        return None, "Error al construir el preprocesador"


def limpiar_nulos(df: pd.DataFrame, columnas_x: List[str], columna_y: str) -> Tuple[Optional[pd.DataFrame], int, Optional[str]]:
    try:
        columnas_limpiar = list(columnas_x)
        columnas_limpiar.append(columna_y)
        antes = len(df)
        df_limpio = df.dropna(subset=columnas_limpiar)
        quitadas = antes - len(df_limpio)
        return df_limpio, quitadas, None
    except KeyError:
        return None, 0, "Error: alguna columna seleccionada no existe en el dataset"
    except Exception:
        return None, 0, "Error al eliminar las filas con valores nulos"


def ajustar_y_vista_previa(preprocesador: ColumnTransformer, df: pd.DataFrame, columnas_x: List[str]) -> Tuple[Optional[Dict], Optional[str]]:
    try:
        X = df[columnas_x]
        X_transformado = preprocesador.fit_transform(X)
        nombres = preprocesador.get_feature_names_out()
        encabezados = []
        for nombre in nombres:
            encabezados.append(str(nombre))
        filas = []
        for i in range(len(X_transformado)):
            if i >= 5:
                break
            fila = []
            for valor in X_transformado[i]:
                fila.append(round(float(valor), 4))
            filas.append(fila)
        return {"encabezados": encabezados, "filas": filas}, None
    except (ValueError, KeyError, TypeError):
        return None, "Error al ajustar el preprocesador"
    except Exception:
        return None, "Error al ajustar el preprocesador"


def guardar_transformador(preprocesador: ColumnTransformer) -> Tuple[Optional[str], Optional[str]]:
    try:
        carpeta = Path("static") / "modelos"
        carpeta.mkdir(parents=True, exist_ok=True)
        fecha = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        ruta = carpeta / f"transformador_{fecha}.pkl"
        joblib.dump(preprocesador, ruta)
        return ruta.as_posix(), None
    except (OSError, ValueError):
        return None, "Error al guardar el transformador"
    except Exception:
        return None, "Error al guardar el transformador"
