import web


class Inicio:
    def GET(self) -> str:
        raise web.seeother("/cargar_csv")


urls = (
    "/", "Inicio",
    "/cargar_csv", "controladores.cargar_csv.CargarCSV",
    "/explorar_datos", "controladores.explorar_datos.ExplorarDatos",
    "/preprocesar", "controladores.preprocesar.Preprocesar",
    "/entrenar", "controladores.entrenar.Entrenar",
    "/predecir", "controladores.predecir.Predecir",
)


def cargar_sesion() -> None:
    web.header("Content-Type", "text/html; charset=utf-8")
    web.ctx.session = web.config._session
    web.ctx.render = render


try:
    render = web.template.render("vistas", base="template", globals={"web": web})
    app = web.application(urls, globals())
    if web.config.get("_session") is None:
        web.config._session = web.session.Session(
            app,
            web.session.DiskStore("sessions"),
            initializer={
                "ruta_csv": None,
                "codificacion": None,
                "columnas_x": [],
                "columna_y": None,
                "escalador": None,
                "columnas_numericas": [],
                "columnas_categoricas": [],
                "categorias": {},
                "ruta_transformador": None,
                "ruta_modelo": None,
                "tipo_modelo": None,
                "mensaje": "",
            },
        )
    else:
        app.add_processor(web.config._session._processor)
    app.add_processor(web.loadhook(cargar_sesion))
except Exception as error:
    raise SystemExit(f"Error al configurar la aplicación: {error}")

if __name__ == "__main__":
    try:
        app.run()
    except Exception as error:
        raise SystemExit(f"Error al iniciar la aplicación: {error}")
