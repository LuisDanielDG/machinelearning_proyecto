import web

from models.etapas import verificar_etapa
from models.prediccion import cargar_pipeline, construir_campos


class Predecir:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "predecir")
        if destino:
            raise web.seeother(destino)
        sesion = web.ctx.session
        try:
            pipeline, error = cargar_pipeline(sesion.ruta_modelo)
            if error or pipeline is None:
                pagina = web.ctx.render.predecir(sesion.mensaje, [], error)
                return str(pagina)
            campos, error = construir_campos(sesion.columnas_numericas, sesion.columnas_categoricas, sesion.categorias, sesion.columnas_x)
            if error:
                pagina = web.ctx.render.predecir(sesion.mensaje, [], error)
                return str(pagina)
            pagina = web.ctx.render.predecir(sesion.mensaje, campos, "")
            return str(pagina)
        except Exception:
            return "Error al mostrar la página de predicción."

    def POST(self) -> str:
        destino = verificar_etapa(web.ctx.session, "predecir")
        if destino:
            raise web.seeother(destino)
        return self.GET()
