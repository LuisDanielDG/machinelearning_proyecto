from datetime import datetime
from ntpath import basename
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import pandas as pd
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt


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


def resumen_estadistico(df: pd.DataFrame) -> Tuple[Optional[List[Dict]], Optional[str]]:
    try:
        resultado = []
        for columna in df.columns:
            datos = df[columna]
            modas = datos.mode()
            moda = "-"
            if not modas.empty:
                moda = modas.iloc[0]
                if pd.api.types.is_numeric_dtype(datos):
                    moda = round(moda, 2)
            resumen = {
                "columna": columna,
                "tipo": str(datos.dtype),
                "no_nulos": int(datos.count()),
                "media": "-",
                "desviacion": "-",
                "minimo": "-",
                "maximo": "-",
                "moda": moda,
            }
            if pd.api.types.is_numeric_dtype(datos):
                resumen["media"] = round(datos.mean(), 2)
                resumen["desviacion"] = round(datos.std(), 2)
                resumen["minimo"] = round(datos.min(), 2)
                resumen["maximo"] = round(datos.max(), 2)
            resultado.append(resumen)
        return resultado, None
    except (ValueError, KeyError):
        return None, "Error al calcular el resumen estadístico"
    except Exception:
        return None, "Error al calcular el resumen estadístico"


def primeros_registros(df: pd.DataFrame) -> Tuple[Optional[Dict], Optional[str]]:
    try:
        encabezados = []
        for columna in df.columns:
            encabezados.append(str(columna))
        filas = []
        for _, registro in df.head(5).iterrows():
            fila = []
            for columna in df.columns:
                valor = registro[columna]
                if pd.isna(valor):
                    fila.append("-")
                else:
                    fila.append(valor)
            filas.append(fila)
        return {"encabezados": encabezados, "filas": filas}, None
    except (ValueError, KeyError):
        return None, "Error al obtener los primeros registros"
    except Exception:
        return None, "Error al obtener los primeros registros"


def generar_histogramas(df: pd.DataFrame) -> Tuple[Optional[List[str]], Optional[str]]:
    try:
        carpeta = Path("static") / "graficas"
        carpeta.mkdir(parents=True, exist_ok=True)
        rutas = []
        for columna in df.columns:
            if len(rutas) >= 6:
                break
            if not pd.api.types.is_numeric_dtype(df[columna]):
                continue
            datos = df[columna]
            if datos.dtype == bool:
                datos = datos.astype(int)
            plt.figure()
            datos.hist()
            plt.title(str(columna))
            plt.xlabel(str(columna))
            plt.ylabel("Frecuencia")
            fecha = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            ruta = carpeta / f"histograma_{fecha}_{len(rutas)}.png"
            plt.savefig(ruta)
            plt.close()
            rutas.append(ruta.as_posix())
        return rutas, None
    except (ValueError, KeyError, TypeError):
        return None, "Error al generar los histogramas"
    except Exception:
        return None, "Error al generar los histogramas"
