from pathlib import Path
from typing import Dict, List, Optional

import web

from models.etapas import verificar_etapa
from models.dataset import (
    ERROR_CSV,
    generar_histogramas,
    leer_csv,
    primeros_registros,
    resumen_estadistico,
)


def armar_graficas(resumen: List[Dict], rutas: List[str]) -> List[Dict]:
    try:
        numericas = []
        for dato in resumen:
            if dato["media"] != "-":
                numericas.append(dato["columna"])
        graficas = []
        for i in range(len(rutas)):
            if i < len(numericas):
                graficas.append({"titulo": numericas[i], "ruta": rutas[i]})
        return graficas
    except Exception:
        return []


def mostrar_exploracion(nombre: str = "", filas: int = 0, columnas: int = 0,
                        resumen: Optional[List[Dict]] = None,
                        registros: Optional[Dict] = None,
                        graficas: Optional[List[Dict]] = None, error: str = "") -> str:
    try:
        plantilla = web.template.frender("views/template.html", globals={"web": web})
        render = web.template.render("views", base=plantilla)
        return str(render.explorar_datos(
            web.ctx.session.mensaje, nombre, filas, columnas, resumen, registros,
            graficas, error
        ))
    except Exception:
        return "Error al mostrar la página de exploración de datos."


class ExplorarDatos:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "explorar_datos")
        if destino:
            raise web.seeother(destino)
        try:
            sesion = web.ctx.session
            df, error = leer_csv(sesion.ruta_csv, sesion.codificacion)
            if error or df is None:
                return mostrar_exploracion(error=ERROR_CSV)
            resumen, error = resumen_estadistico(df)
            if error:
                return mostrar_exploracion(error=error)
            registros, error = primeros_registros(df)
            if error:
                return mostrar_exploracion(error=error)
            rutas, error = generar_histogramas(df)
            if error:
                return mostrar_exploracion(error=error)
            graficas = armar_graficas(resumen, rutas)
            nombre = Path(sesion.ruta_csv).name
            partes = nombre.split("_", 2)
            if len(partes) == 3 and len(partes[0]) == 8 and len(partes[1]) == 6:
                if partes[0].isdigit() and partes[1].isdigit():
                    nombre = partes[2]
            filas, columnas = df.shape
            return mostrar_exploracion(nombre, filas, columnas, resumen, registros, graficas)
        except (ValueError, KeyError):
            return mostrar_exploracion(error=ERROR_CSV)
        except Exception:
            return mostrar_exploracion(error=ERROR_CSV)
