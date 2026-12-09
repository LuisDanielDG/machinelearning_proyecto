from typing import Dict, List, Optional, Tuple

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
