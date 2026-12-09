import web


class CargarCSV:
    def GET(self) -> str:
        try:
            pagina = web.ctx.render.cargar_csv(web.ctx.session.mensaje)
            web.ctx.session.mensaje = ""
            return str(pagina)
        except Exception:
            return "Error al mostrar la página de carga de CSV."
