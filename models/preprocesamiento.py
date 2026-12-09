from typing import Dict, List, Optional, Tuple

import pandas as pd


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
