import web

from modelo.etapas import verificar_etapa


class ExplorarDatos:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "explorar_datos")
        if destino:
            raise web.seeother(destino)
        try:
            pagina = web.ctx.render.explorar_datos(web.ctx.session.mensaje)
            return str(pagina)
        except Exception:
            return "Error al mostrar la página de exploración de datos."

    def POST(self) -> str:
        destino = verificar_etapa(web.ctx.session, "explorar_datos")
        if destino:
            raise web.seeother(destino)
        return self.GET()
