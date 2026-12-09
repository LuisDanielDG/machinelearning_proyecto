from pathlib import Path

import web

from models.dataset import ERROR_CSV, detectar_y_leer, guardar_archivo, validar_extension


def mostrar_formulario(error: str = "") -> str:
    try:
        plantilla = web.template.frender("vistas/template.html", globals={"web": web})
        render = web.template.render("views", base=plantilla)
        return str(render.cargar_csv(web.ctx.session.mensaje, error))
    except Exception:
        return ERROR_CSV


class CargarCSV:
    def GET(self) -> str:
        return mostrar_formulario()

    def POST(self) -> str:
        ruta = None
        try:
            datos = web.input(archivo={})
            archivo = datos.archivo
            valido, error = validar_extension(archivo.filename)
            if not valido:
                return mostrar_formulario(ERROR_CSV)
            ruta, error = guardar_archivo(archivo.filename, archivo.file.read())
            if error or ruta is None:
                return mostrar_formulario(ERROR_CSV)
            df, codificacion, error = detectar_y_leer(ruta)
            if error or df is None:
                raise ValueError(ERROR_CSV)
            sesion = web.ctx.session
            sesion.ruta_csv = ruta
            sesion.codificacion = codificacion
            sesion.columnas_x = []
            sesion.columna_y = None
            sesion.escalador = None
            sesion.columnas_numericas = []
            sesion.columnas_categoricas = []
            sesion.categorias = {}
            sesion.ruta_transformador = None
            sesion.ruta_modelo = None
            sesion.tipo_modelo = None
        except Exception:
            if ruta is not None:
                try:
                    Path(ruta).unlink(missing_ok=True)
                except OSError:
                    return mostrar_formulario(ERROR_CSV)
                except Exception:
                    return mostrar_formulario(ERROR_CSV)
            return mostrar_formulario(ERROR_CSV)
        raise web.seeother("/explorar_datos")
