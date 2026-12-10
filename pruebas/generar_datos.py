import os
import numpy as np
import pandas as pd
from typing import Optional, Tuple


def generar_clientes(ruta: str) -> Tuple[bool, Optional[str]]:
    try:
        np.random.seed(123)
        n = 150
        edad = np.random.randint(18, 66, n)
        ingreso = np.random.randint(800000, 6000001, n)
        ciudad = np.random.choice(["Bogota", "Medellin", "Cali"], n)
        comprador = np.random.choice(["si", "no"], n)
        df = pd.DataFrame({
            "edad": edad,
            "ingreso": ingreso,
            "ciudad": ciudad,
            "comprador": comprador,
        })
        df.to_csv(ruta, index=False, encoding="utf-8")
        return True, None
    except Exception as error:
        return False, f"No se pudo crear clientes.csv: {error}"


def generar_casas_colonia(ruta: str) -> Tuple[bool, Optional[str]]:
    try:
        np.random.seed(456)
        n = 120
        metros_cuadrados = np.random.randint(50, 251, n)
        habitaciones = np.random.randint(1, 6, n)
        colonia = np.random.choice(["Centro", "Norte", "Sur"], n)
        ruido = np.random.normal(0, 150000, n)
        precio = metros_cuadrados * 15000 + habitaciones * 200000 + ruido
        df = pd.DataFrame({
            "metros_cuadrados": metros_cuadrados,
            "habitaciones": habitaciones,
            "colonia": colonia,
            "precio": precio,
        })
        df.to_csv(ruta, index=False, encoding="utf-8")
        return True, None
    except Exception as error:
        return False, f"No se pudo crear casas_colonia.csv: {error}"


def generar_latin1(ruta: str) -> Tuple[bool, Optional[str]]:
    try:
        df = pd.DataFrame({
            "nombre": ["José", "María", "Andrés", "Lucía", "Ramón"],
            "ciudad": ["Bogotá", "Medellín", "Cali", "Pereira", "Manizales"],
            "año": [2019, 2020, 2021, 2022, 2023],
            "descripción": ["café", "niño", "árbol", "música", "canción"],
        })
        df.to_csv(ruta, index=False, encoding="latin-1")
        return True, None
    except Exception as error:
        return False, f"No se pudo crear el CSV Latin-1: {error}"


def main() -> None:
    try:
        carpeta = os.path.dirname(os.path.abspath(__file__))
        datos = os.path.abspath(os.path.join(carpeta, "..", "datos_prueba"))
        if not os.path.exists(datos):
            os.makedirs(datos)

        tareas = [
            (generar_clientes, os.path.join(datos, "clientes.csv")),
            (generar_casas_colonia, os.path.join(datos, "casas_colonia.csv")),
            (generar_latin1, os.path.join(datos, "datos_latin1.csv")),
        ]

        for funcion, ruta in tareas:
            ok, error = funcion(ruta)
            if ok:
                print(f"Archivo creado: {ruta}")
            else:
                print(error)
    except Exception as error:
        print(f"Error general: {error}")


if __name__ == "__main__":
    main()
