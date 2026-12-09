from typing import List, Optional, Tuple

import pandas as pd
from sklearn.model_selection import train_test_split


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
