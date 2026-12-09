import web


class Inicio:
    def GET(self) -> str:
        return "Hola"


urls = ("/", "Inicio")
app = web.application(urls, globals())

if __name__ == "__main__":
    try:
        app.run()
    except Exception as error:
        raise SystemExit(f"Error al iniciar la aplicación: {error}")
