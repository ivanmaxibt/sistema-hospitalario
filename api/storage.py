from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent


def cargar_json(nombre_archivo):
    ruta = BASE_DIR / nombre_archivo

    if not ruta.exists():
        return []

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except json.JSONDecodeError:
        return []


def guardar_json(nombre_archivo, datos):
    ruta = BASE_DIR / nombre_archivo

    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(
            datos,
            archivo,
            indent=4,
            ensure_ascii=False
        )

def obtener_por_id(nombre_archivo, id):

    datos = cargar_json(nombre_archivo)

    for elemento in datos:

        if elemento["id"] == id:
            return elemento

    return None


def eliminar_por_id(nombre_archivo, id):

    datos = cargar_json(nombre_archivo)

    for elemento in datos:

        if elemento["id"] == id:

            datos.remove(elemento)

            guardar_json(nombre_archivo, datos)

            return True

    return False