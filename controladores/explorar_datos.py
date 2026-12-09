import web


class ExplorarDatos:
    def GET(self) -> str:
        try:
            pagina = web.ctx.render.explorar_datos(web.ctx.session.mensaje)
            web.ctx.session.mensaje = ""
            return str(pagina)
        except Exception:
            return "Error al mostrar la página de exploración de datos."
