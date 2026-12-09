from typing import Dict, List, Optional, Tuple

import joblib
from sklearn.pipeline import Pipeline


def cargar_pipeline(ruta: str) -> Tuple[Optional[Pipeline], Optional[str]]:
    try:
        pipeline = joblib.load(ruta)
        return pipeline, None
    except (OSError, ValueError, KeyError):
        return None, "Error al cargar el modelo entrenado"
    except Exception:
        return None, "Error al cargar el modelo entrenado"


def construir_campos(columnas_numericas: List[str], columnas_categoricas: List[str], categorias: Dict[str, List[str]], columnas_x: List[str]) -> Tuple[Optional[List[Dict]], Optional[str]]:
    try:
        campos = []
        for columna in columnas_x:
            if columna in columnas_numericas:
                campo = {"nombre": columna, "tipo": "numero", "opciones": []}
            else:
                opciones = categorias.get(columna, [])
                campo = {"nombre": columna, "tipo": "lista", "opciones": opciones}
            campos.append(campo)
        return campos, None
    except (KeyError, TypeError):
        return None, "Error al construir los campos del formulario"
    except Exception:
        return None, "Error al construir los campos del formulario"
