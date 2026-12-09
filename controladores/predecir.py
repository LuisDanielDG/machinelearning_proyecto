import web

from modelo.etapas import verificar_etapa


class Predecir:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "predecir")
        if destino:
            raise web.seeother(destino)
        try:
            pagina = web.ctx.render.predecir(web.ctx.session.mensaje)
            return str(pagina)
        except Exception:
            return "Error al mostrar la página de predicción."

    def POST(self) -> str:
        destino = verificar_etapa(web.ctx.session, "predecir")
        if destino:
            raise web.seeother(destino)
        return self.GET()
