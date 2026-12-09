import web

from models.etapas import verificar_etapa


class Preprocesar:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "preprocesar")
        if destino:
            raise web.seeother(destino)
        try:
            pagina = web.ctx.render.preprocesar(web.ctx.session.mensaje)
            return str(pagina)
        except Exception:
            return "Error al mostrar la página de preprocesamiento."

    def POST(self) -> str:
        destino = verificar_etapa(web.ctx.session, "preprocesar")
        if destino:
            raise web.seeother(destino)
        return self.GET()
