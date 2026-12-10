from typing import Dict, Optional

import web

from models.dataset import leer_csv
from models.entrenamiento import (
    crear_pipeline,
    evaluar_clasificacion,
    evaluar_regresion,
    guardar_pipeline,
    preparar_datos,
    validar_objetivo,
)
from models.etapas import verificar_etapa
from models.preprocesamiento import construir_preprocesador


def mostrar_pagina(sesion: Dict, tipo_modelo: str, resultado: Optional[Dict], error: str) -> str:
    texto_x = ", ".join(sesion.columnas_x)
    pagina = web.ctx.render.entrenar(sesion.mensaje, texto_x, sesion.columna_y, sesion.escalador, tipo_modelo, resultado, error, sesion.ruta_modelo)
    return str(pagina)


class Entrenar:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "entrenar")
        if destino:
            raise web.seeother(destino)
        try:
            sesion = web.ctx.session
            return mostrar_pagina(sesion, "lineal", None, "")
        except Exception:
            return "Error al mostrar la página de entrenamiento."

    def POST(self) -> str:
        destino = verificar_etapa(web.ctx.session, "entrenar")
        if destino:
            raise web.seeother(destino)
        sesion = web.ctx.session
        try:
            entrada = web.input(tipo_modelo="lineal", porcentaje_prueba="20", semilla="123")
            tipo_modelo = entrada.tipo_modelo
            porcentaje_prueba = float(entrada.porcentaje_prueba)
            semilla = int(entrada.semilla)
            df, error = leer_csv(sesion.ruta_csv, sesion.codificacion)
            if error or df is None:
                return mostrar_pagina(sesion, tipo_modelo, None, error)
            y = df[sesion.columna_y]
            valido, error = validar_objetivo(y, tipo_modelo)
            if error:
                return mostrar_pagina(sesion, tipo_modelo, None, error)
            datos, error = preparar_datos(df, sesion.columnas_x, sesion.columna_y, porcentaje_prueba, semilla)
            if error:
                return mostrar_pagina(sesion, tipo_modelo, None, error)
            X_train, X_test, y_train, y_test = datos
            preprocesador, error = construir_preprocesador(sesion.columnas_numericas, sesion.columnas_categoricas, sesion.escalador)
            if error:
                return mostrar_pagina(sesion, tipo_modelo, None, error)
            pipeline, error = crear_pipeline(preprocesador, tipo_modelo)
            if error:
                return mostrar_pagina(sesion, tipo_modelo, None, error)
            pipeline.fit(X_train, y_train)
            if tipo_modelo == "logistica":
                resultado, error = evaluar_clasificacion(pipeline, X_test, y_test)
            else:
                resultado, error = evaluar_regresion(pipeline, X_test, y_test)
            if error:
                return mostrar_pagina(sesion, tipo_modelo, None, error)
            ruta_modelo, error = guardar_pipeline(pipeline)
            if error:
                return mostrar_pagina(sesion, tipo_modelo, resultado, error)
            sesion.ruta_modelo = ruta_modelo
            sesion.tipo_modelo = tipo_modelo
            return mostrar_pagina(sesion, tipo_modelo, resultado, "")
        except ValueError:
            return mostrar_pagina(sesion, "lineal", None, "El porcentaje y la semilla deben ser numéricos")
        except Exception:
            return mostrar_pagina(sesion, "lineal", None, "Error al entrenar el modelo")
