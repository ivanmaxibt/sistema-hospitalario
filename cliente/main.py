from menu import menu_principal
from api_client import verificar_conexion


if __name__ == "__main__":


    print("\nIniciando Sistema Hospitalario...")


    if verificar_conexion():

        print("✅ API conectada correctamente\n")

        menu_principal()


    else:

        print(
            "❌ No se pudo conectar con la API."
        )

        print(
            "Ejecute primero el servidor FastAPI."
        )