from typing import Dict, Optional


def verificar_etapa(sesion: Dict, etapa: str) -> Optional[str]:
    try:
        if etapa in ("explorar_datos", "preprocesar"):
            if not sesion.get("ruta_csv"):
                sesion["mensaje"] = "Debe cargar un archivo CSV antes de continuar."
                return "/cargar_csv"
        elif etapa == "entrenar":
            if not sesion.get("columnas_x") or not sesion.get("columna_y") or not sesion.get("ruta_transformador"):
                sesion["mensaje"] = "Debe seleccionar X e y y guardar el preprocesamiento antes de entrenar."
                return "/preprocesar"
        elif etapa == "predecir":
            if not sesion.get("ruta_modelo"):
                sesion["mensaje"] = "Debe entrenar y guardar un modelo antes de predecir."
                return "/entrenar"
        return None
    except (KeyError, ValueError, TypeError):
        sesion["mensaje"] = "No se pudo verificar la etapa. Vuelva a cargar el CSV."
        return "/cargar_csv"
    except Exception:
        sesion["mensaje"] = "No se pudo consultar la sesión. Vuelva a cargar el CSV."
        return "/cargar_csv"
