from typing import Dict, List, Optional, Tuple

import joblib
import pandas as pd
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


def predecir(pipeline: Pipeline, valores: Dict[str, str], columnas_x: List[str], columnas_numericas: List[str], tipo_modelo: str) -> Tuple[Optional[Dict[str, object]], Optional[str]]:
    try:
        fila = {}
        for columna in columnas_x:
            valor = valores.get(columna, "")
            if valor is None or str(valor).strip() == "":
                return None, "Debe completar todos los campos del formulario"
            if columna in columnas_numericas:
                try:
                    fila[columna] = float(valor)
                except (ValueError, TypeError):
                    return None, "Debe ingresar un valor numérico válido en cada campo"
            else:
                fila[columna] = valor
        X = pd.DataFrame([fila], columns=columnas_x)
        y_pred = pipeline.predict(X)
        if tipo_modelo == "logistica":
            probabilidades_array = pipeline.predict_proba(X)[0]
            clases = list(pipeline.named_steps["modelo"].classes_)
            probabilidades = {}
            for i in range(len(clases)):
                probabilidades[str(clases[i])] = float(probabilidades_array[i])
            prediccion = y_pred[0]
            indice = clases.index(prediccion)
            probabilidad = float(probabilidades_array[indice])
        else:
            prediccion = float(y_pred[0])
            probabilidad = None
            probabilidades = {}
        resultado = {
            "prediccion": prediccion,
            "probabilidad": probabilidad,
            "probabilidades": probabilidades,
        }
        return resultado, None
    except ValueError:
        return None, "Error al realizar la predicción"
    except Exception:
        return None, "Error al realizar la predicción"
