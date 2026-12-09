import web

from models.etapas import verificar_etapa


class Entrenar:
    def GET(self) -> str:
        destino = verificar_etapa(web.ctx.session, "entrenar")
        if destino:
            raise web.seeother(destino)
        try:
            sesion = web.ctx.session
            texto_x = ", ".join(sesion.columnas_x)
            pagina = web.ctx.render.entrenar(sesion.mensaje, texto_x, sesion.columna_y, sesion.escalador)
            return str(pagina)
        except Exception:
            return "Error al mostrar la página de entrenamiento."

    def POST(self) -> str:
        destino = verificar_etapa(web.ctx.session, "entrenar")
        if destino:
            raise web.seeother(destino)
        return self.GET()
