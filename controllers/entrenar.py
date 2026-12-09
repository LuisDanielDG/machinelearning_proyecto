import web

from models.etapas import verificar_etapa


class Entrenar:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "entrenar")
        if destino:
            raise web.seeother(destino)
        try:
            pagina = web.ctx.render.entrenar(web.ctx.session.mensaje)
            return str(pagina)
        except Exception:
            return "Error al mostrar la página de entrenamiento."

    def POST(self) -> str:
        destino = verificar_etapa(web.ctx.session, "entrenar")
        if destino:
            raise web.seeother(destino)
        return self.GET()
