from pacientes import menu_pacientes
from medicos import menu_medicos
from internaciones import menu_internaciones

def menu_principal():

    while True:

        print("\n==============================")
        print(" SISTEMA HOSPITALARIO")
        print("==============================")
        print("1 - Gestionar Pacientes")
        print("2 - Gestionar Médicos")
        print("3 - Gestionar Internaciones")
        print("4 - Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            menu_pacientes()

        elif opcion == "2":
            menu_medicos()

        elif opcion == "3":
            menu_internaciones()

        elif opcion == "4":
            break

        else:
            print("\nOpción inválida.")