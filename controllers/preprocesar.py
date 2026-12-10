from typing import List

import pandas as pd
import web

from models.dataset import ERROR_CSV, leer_csv
from models.etapas import verificar_etapa
from models.preprocesamiento import (
    ajustar_y_vista_previa,
    construir_preprocesador,
    guardar_transformador,
    limpiar_nulos,
    obtener_categorias,
    separar_columnas,
)


ERROR_SELECCION = "Debe seleccionar al menos una variable independiente (X) y una variable objetivo (y)"
ERROR_Y_EN_X = "La variable objetivo (y) no puede estar dentro de las variables independientes (X)"


def listar_columnas(df: pd.DataFrame) -> List[str]:
    try:
        columnas = []
        for columna in df.columns:
            columnas.append(str(columna))
        return columnas
    except Exception:
        return []


class Preprocesar:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "preprocesar")
        if destino:
            raise web.seeother(destino)
        try:
            sesion = web.ctx.session
            df, error = leer_csv(sesion.ruta_csv, sesion.codificacion)
            if error or df is None:
                pagina = web.ctx.render.preprocesar(ERROR_CSV, [], [], "", "estandar", ERROR_CSV, None, 0)
                return str(pagina)
            columnas = listar_columnas(df)
            pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, [], "", "estandar", "", None, 0)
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
                pagina = web.ctx.render.preprocesar(ERROR_CSV, [], columnas_x, columna_y, escalador, ERROR_CSV, None, 0)
                return str(pagina)
            columnas = listar_columnas(df)
            if not columnas_x or not columna_y:
                pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, ERROR_SELECCION, None, 0)
                return str(pagina)
            if columna_y in columnas_x:
                pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, ERROR_Y_EN_X, None, 0)
                return str(pagina)
            df_limpio, filas_quitadas, error = limpiar_nulos(df, columnas_x, columna_y)
            if error:
                pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, error, None, 0)
                return str(pagina)
            columnas_numericas, columnas_categoricas, error = separar_columnas(df_limpio, columnas_x)
            if error:
                pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, error, None, 0)
                return str(pagina)
            preprocesador, error = construir_preprocesador(columnas_numericas, columnas_categoricas, escalador)
            if error:
                pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, error, None, 0)
                return str(pagina)
            vista_previa, error = ajustar_y_vista_previa(preprocesador, df_limpio, columnas_x)
            if error:
                pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, error, None, 0)
                return str(pagina)
            categorias, error = obtener_categorias(df_limpio, columnas_categoricas)
            if error:
                pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, error, None, 0)
                return str(pagina)
            ruta_transformador, error = guardar_transformador(preprocesador)
            if error:
                pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, error, None, 0)
                return str(pagina)
            sesion.columnas_x = columnas_x
            sesion.columna_y = columna_y
            sesion.escalador = escalador
            sesion.columnas_numericas = columnas_numericas
            sesion.columnas_categoricas = columnas_categoricas
            sesion.categorias = categorias
            sesion.ruta_transformador = ruta_transformador
            pagina = web.ctx.render.preprocesar(sesion.mensaje, columnas, columnas_x, columna_y, escalador, "", vista_previa, filas_quitadas)
            return str(pagina)
        except Exception:
            return "Error al procesar el formulario de preprocesamiento."
