from crud import (
    listar,
    buscar,
    modificar,
    eliminar,
    leer_valor
)

from api_client import get, post
from logs import registrar
from config import USUARIO

RECURSO = "/internaciones/"
NOMBRE = "Internacion"


CAMPOS_MODIFICAR = [

    ("id", int),
    ("paciente_id", int),
    ("medico_id", int),
    ("fecha_ingreso", str),
    ("diagnostico", str),
    ("habitacion", int),
    ("estado", str)

]


def seleccionar_paciente():

    respuesta = get("/pacientes/")

    if respuesta is None:
        return None

    if respuesta.status_code != 200:
        print("❌ No se pudieron obtener los pacientes.")
        return None

    pacientes = respuesta.json()

    if len(pacientes) == 0:

        print("No hay pacientes cargados.")

        return None

    print("\nPacientes disponibles:\n")

    for paciente in pacientes:

        print(
            f"{paciente['id']} - {paciente['nombre']} {paciente['apellido']}"
        )

    return leer_valor(
        "Seleccione paciente",
        int
    )


def seleccionar_medico():

    respuesta = get("/medicos/")

    if respuesta is None:
        return None

    if respuesta.status_code != 200:
        print("❌ No se pudieron obtener los médicos.")
        return None

    medicos = respuesta.json()

    if len(medicos) == 0:

        print("No hay médicos cargados.")

        return None

    print("\nMédicos disponibles:\n")

    for medico in medicos:

        print(
            f"{medico['id']} - {medico['nombre']} {medico['apellido']} ({medico['especialidad']})"
        )

    return leer_valor(
        "Seleccione médico",
        int
    )


def alta_internacion():

    print("\n=== ALTA INTERNACIÓN ===")

    paciente = seleccionar_paciente()

    if paciente is None:
        return

    medico = seleccionar_medico()

    if medico is None:
        return

    datos = {

        "id": leer_valor(
            "ID Internación",
            int
        ),

        "paciente_id": paciente,

        "medico_id": medico,

        "fecha_ingreso": leer_valor(
            "Fecha ingreso"
        ),

        "diagnostico": leer_valor(
            "Diagnóstico"
        ),

        "habitacion": leer_valor(
            "Habitación",
            int
        ),

        "estado": leer_valor(
            "Estado"
        )

    }

    respuesta = post(
        RECURSO,
        datos
    )

    if respuesta is None:
        return

    if respuesta.status_code == 201:

        print(
            "\n✅ Internación creada correctamente."
        )

        registrar(
            USUARIO,
            "Alta Internación"
        )

    else:

        print("\n❌ Error al crear la internación.")

        try:
            print(respuesta.json())
        except Exception:
            print("Error desconocido.")


def menu_internaciones():

    while True:

        print("\n========================")
        print("    INTERNACIONES")
        print("========================")
        print("1 - Alta")
        print("2 - Buscar")
        print("3 - Modificar")
        print("4 - Eliminar")
        print("5 - Listar")
        print("6 - Volver")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":

            alta_internacion()

        elif opcion == "2":

            buscar(
                RECURSO,
                NOMBRE
            )

        elif opcion == "3":

            modificar(
                RECURSO,
                CAMPOS_MODIFICAR,
                NOMBRE
            )

        elif opcion == "4":

            eliminar(
                RECURSO,
                NOMBRE
            )

        elif opcion == "5":

            listar(
                RECURSO,
                NOMBRE
            )

        elif opcion == "6":

            break

        else:

            print("\n❌ Opción inválida.")