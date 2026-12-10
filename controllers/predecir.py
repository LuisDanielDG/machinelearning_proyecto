from typing import Dict, List, Optional

import web

from models.etapas import verificar_etapa
from models.prediccion import cargar_pipeline, construir_campos, predecir


def mostrar_pagina(sesion: Dict, campos: List[Dict], valores: Dict, resultado: Optional[Dict], error: str) -> str:
    for campo in campos:
        campo["valor"] = valores.get(campo["nombre"], "")
    pagina = web.ctx.render.predecir(sesion.mensaje, campos, resultado, sesion.tipo_modelo, error)
    return str(pagina)


class Predecir:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "predecir")
        if destino:
            raise web.seeother(destino)
        sesion = web.ctx.session
        try:
            pipeline, error = cargar_pipeline(sesion.ruta_modelo)
            if error or pipeline is None:
                return mostrar_pagina(sesion, [], {}, None, error)
            campos, error = construir_campos(sesion.columnas_numericas, sesion.columnas_categoricas, sesion.categorias, sesion.columnas_x)
            if error:
                return mostrar_pagina(sesion, [], {}, None, error)
            return mostrar_pagina(sesion, campos, {}, None, "")
        except Exception:
            return "Error al mostrar la página de predicción."

    def POST(self) -> str:
        destino = verificar_etapa(web.ctx.session, "predecir")
        if destino:
            raise web.seeother(destino)
        sesion = web.ctx.session
        try:
            pipeline, error = cargar_pipeline(sesion.ruta_modelo)
            if error or pipeline is None:
                return mostrar_pagina(sesion, [], {}, None, error)
            campos, error = construir_campos(sesion.columnas_numericas, sesion.columnas_categoricas, sesion.categorias, sesion.columnas_x)
            if error:
                return mostrar_pagina(sesion, [], {}, None, error)
            entrada = web.input()
            valores = {}
            for columna in sesion.columnas_x:
                valores[columna] = entrada.get(columna, "")
            resultado, error = predecir(pipeline, valores, sesion.columnas_x, sesion.columnas_numericas, sesion.tipo_modelo)
            return mostrar_pagina(sesion, campos, valores, resultado, error)
        except Exception:
            return "Error al procesar el formulario de predicción."
