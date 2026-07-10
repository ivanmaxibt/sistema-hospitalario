from crud import (
    alta,
    listar,
    buscar,
    modificar,
    eliminar
)


RECURSO = "/pacientes/"

NOMBRE = "Paciente"


CAMPOS = [

    ("id", int),
    ("dni", str),
    ("nombre", str),
    ("apellido", str),
    ("edad", int),
    ("telefono", str),
    ("obra_social", str)

]


def menu_pacientes():

    while True:

        print("\n================")
        print(" PACIENTES")
        print("================")
        print("1 - Alta")
        print("2 - Buscar")
        print("3 - Modificar")
        print("4 - Eliminar")
        print("5 - Listar")
        print("6 - Volver")


        opcion = input("> ")


        if opcion == "1":

            alta(
                RECURSO,
                CAMPOS,
                NOMBRE
            )


        elif opcion == "2":

            buscar(
                RECURSO,
                NOMBRE
            )


        elif opcion == "3":

            modificar(
                RECURSO,
                CAMPOS,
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

            print("Opción inválida")