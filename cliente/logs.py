from datetime import datetime


ARCHIVO_LOG = "logs.txt"


def registrar(usuario, operacion):

    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with open(ARCHIVO_LOG, "a", encoding="utf-8") as archivo:

        archivo.write(
            f"{fecha} | {usuario} | {operacion}\n"
        )