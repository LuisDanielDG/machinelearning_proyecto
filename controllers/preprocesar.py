from typing import List

import web

from models.dataset import ERROR_CSV, leer_csv
from models.etapas import verificar_etapa


ERROR_SELECCION = "Debe seleccionar al menos una variable independiente (X) y una variable objetivo (y)"
ERROR_Y_EN_X = "La variable objetivo (y) no puede estar dentro de las variables independientes (X)"


def listar_columnas(df) -> List[str]:
    columnas = []
    for columna in df.columns:
        columnas.append(str(columna))
    return columnas


class Preprocesar:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "preprocesar")
        if destino:
            raise web.seeother(destino)
        try:
            sesion = web.ctx.session
            df, error = leer_csv(sesion.ruta_csv, sesion.codificacion)
            if error or df is None:
                pagina = web.ctx.render.preprocesar(ERROR_CSV, [], [], "", "estandar", ERROR_CSV)
                return str(pagina)
            columnas = listar_columnas(df)
            pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, [], "", "estandar", "")
            return str(pagina)
        except Exception:
            return "Error al mostrar la página de preprocesamiento."

    def POST(self) -> str:
        destino = verificar_etapa(web.ctx.session, "preprocesar")
        if destino:
            raise web.seeother(destino)
        try:
            sesion = web.ctx.session
            entrada = web.input(columnas_x=[], columna_y="", escalador="estandar")
            columnas_x = entrada.columnas_x
            if isinstance(columnas_x, str):
                columnas_x = [columnas_x]
            columna_y = entrada.columna_y
            escalador = entrada.escalador
            df, error = leer_csv(sesion.ruta_csv, sesion.codificacion)
            if error or df is None:
                pagina = web.ctx.render.preprocesar(ERROR_CSV, [], columnas_x, columna_y, escalador, ERROR_CSV)
                return str(pagina)
            columnas = listar_columnas(df)
            if not columnas_x or not columna_y:
                pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, ERROR_SELECCION)
                return str(pagina)
            if columna_y in columnas_x:
                pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, ERROR_Y_EN_X)
                return str(pagina)
            pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, "")
            return str(pagina)
        except Exception:
            return "Error al procesar el formulario de preprocesamiento."
