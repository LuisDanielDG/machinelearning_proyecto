import joblib
import pandas as pd
from typing import Dict, List, Optional, Tuple


RUTA_MODELO = "static/modelos/modelo_20261209_035437.pkl"

FILAS_NUEVAS = [
    {"metros_cuadrados": 80},
    {"metros_cuadrados": 150},
]


def cargar_modelo(ruta: str) -> Tuple[Optional[object], Optional[str]]:
    try:
        modelo = joblib.load(ruta)
        return modelo, None
    except (OSError, ValueError, KeyError):
        return None, "Error al cargar el modelo entrenado"
    except Exception:
        return None, "Error al cargar el modelo entrenado"


def crear_datos(filas: List[Dict[str, object]]) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
    try:
        df = pd.DataFrame(filas)
        return df, None
    except (ValueError, KeyError, TypeError):
        return None, "Error al crear los datos nuevos"
    except Exception:
        return None, "Error al crear los datos nuevos"


def mostrar_predicciones(modelo: object, df: pd.DataFrame) -> Optional[str]:
    try:
        print("Datos nuevos sin transformar:")
        print(df.to_string(index=False))
        predicciones = modelo.predict(df)
        print("Predicciones:")
        print(predicciones)
        if hasattr(modelo, "predict_proba"):
            probabilidades = modelo.predict_proba(df)
            print("Probabilidades:")
            print(probabilidades)
        return None
    except (ValueError, KeyError, TypeError):
        return "Error al realizar las predicciones"
    except Exception:
        return "Error al realizar las predicciones"


def main() -> None:
    try:
        modelo, error = cargar_modelo(RUTA_MODELO)
        if error:
            print(error)
            return
        df, error = crear_datos(FILAS_NUEVAS)
        if error:
            print(error)
            return
        error = mostrar_predicciones(modelo, df)
        if error:
            print(error)
    except Exception as error:
        print(f"Error general: {error}")


if __name__ == "__main__":
    main()
