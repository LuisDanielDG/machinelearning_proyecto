from datetime import datetime
from ntpath import basename
from pathlib import Path
from typing import Optional, Tuple

import pandas as pd


ERROR_CSV = "Error al leer el archivo CSV. Verifique el formato y la codificación"


def guardar_archivo(nombre_original: str, contenido: bytes) -> Tuple[Optional[str], Optional[str]]:
    try:
        nombre = basename(nombre_original)
        valido, error = validar_extension(nombre)
        if not valido:
            return None, error
        fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
        ruta = Path("static") / "csv" / f"{fecha}_{nombre}"
        with ruta.open("xb") as archivo:
            archivo.write(contenido)
        return ruta.as_posix(), None
    except (ValueError, OSError):
        return None, "Error al guardar el archivo CSV"
    except Exception:
        return None, "Error al guardar el archivo CSV"


def validar_extension(nombre: str) -> Tuple[bool, Optional[str]]:
    try:
        if not nombre.lower().endswith(".csv"):
            return False, ERROR_CSV
        return True, None
    except Exception:
        return False, ERROR_CSV


def leer_csv(ruta: str, codificacion: str) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
    try:
        df = pd.read_csv(ruta, encoding=codificacion)
        if df.empty:
            return None, ERROR_CSV
        return df, None
    except pd.errors.EmptyDataError:
        return None, ERROR_CSV
    except pd.errors.ParserError:
        return None, ERROR_CSV
    except UnicodeDecodeError:
        return None, ERROR_CSV
    except (ValueError, KeyError, OSError):
        return None, ERROR_CSV
    except Exception:
        return None, ERROR_CSV


def detectar_y_leer(ruta: str) -> Tuple[Optional[pd.DataFrame], Optional[str], Optional[str]]:
    try:
        codificacion = "utf-8"
        try:
            df = pd.read_csv(ruta, encoding=codificacion)
        except UnicodeDecodeError:
            codificacion = "latin-1"
            df = pd.read_csv(ruta, encoding=codificacion)
        if df.empty:
            return None, None, ERROR_CSV
        return df, codificacion, None
    except pd.errors.EmptyDataError:
        return None, None, ERROR_CSV
    except pd.errors.ParserError:
        return None, None, ERROR_CSV
    except UnicodeDecodeError:
        return None, None, ERROR_CSV
    except (ValueError, KeyError, OSError):
        return None, None, ERROR_CSV
    except Exception:
        return None, None, ERROR_CSV
