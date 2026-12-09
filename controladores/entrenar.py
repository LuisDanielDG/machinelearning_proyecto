import web


class Entrenar:
    def GET(self) -> str:
        try:
            pagina = web.ctx.render.entrenar(web.ctx.session.mensaje)
            web.ctx.session.mensaje = ""
            return str(pagina)
        except Exception:
            return "Error al mostrar la página de entrenamiento."
