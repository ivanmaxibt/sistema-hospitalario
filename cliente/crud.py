from api_client import get, post, put, delete
from logs import registrar
from config import USUARIO


def leer_valor(texto, tipo=str):

    while True:

        valor = input(f"{texto}: ").strip()

        if tipo == str:

            if valor == "":
                print("❌ Campo obligatorio.")
                continue

            return valor


        if tipo == int:

            try:

                numero = int(valor)

                if numero < 0:
                    print("❌ El valor no puede ser negativo.")
                    continue

                return numero


            except ValueError:

                print("❌ Debe ingresar un número.")



def leer_registro(campos):

    registro = {}

    print()

    for nombre, tipo in campos:

        etiqueta = nombre.replace("_", " ").title()

        registro[nombre] = leer_valor(
            etiqueta,
            tipo
        )

    return registro



def verificar_respuesta(respuesta):

    if respuesta is None:
        return False

    return True



def mostrar_error(respuesta):

    if respuesta is None:

        print(
            "❌ No se pudo conectar con la API."
        )

        return


    try:

        mensaje = respuesta.json()

        print(
            "❌ Error:",
            mensaje
        )


    except:

        print(
            "❌ Error inesperado."
        )



def alta(recurso, campos, nombre):

    print(
        f"\n=== ALTA {nombre.upper()} ==="
    )

    datos = leer_registro(campos)


    respuesta = post(
        recurso,
        datos
    )


    if not verificar_respuesta(respuesta):

        return


    if respuesta.status_code == 201:

        print(
            f"✅ {nombre} creado correctamente."
        )


        registrar(
            USUARIO,
            f"Alta {nombre}"
        )


    else:

        mostrar_error(respuesta)



def listar(recurso, nombre):

    respuesta = get(recurso)


    if not verificar_respuesta(respuesta):

        return


    if respuesta.status_code != 200:

        mostrar_error(respuesta)

        return



    datos = respuesta.json()


    print(
        f"\n=== LISTADO DE {nombre.upper()} ==="
    )


    if len(datos) == 0:

        print(
            "No hay registros."
        )

        return



    for registro in datos:

        print(
            "\n--------------------"
        )


        for clave, valor in registro.items():

            etiqueta = clave.replace(
                "_",
                " "
            ).title()

            print(
                f"{etiqueta}: {valor}"
            )



def buscar(recurso, nombre):

    print(
        f"\n=== BUSCAR {nombre.upper()} ==="
    )


    id = leer_valor(
        "ID",
        int
    )


    respuesta = get(
        f"{recurso}{id}"
    )


    if not verificar_respuesta(respuesta):

        return



    if respuesta.status_code == 200:


        registro = respuesta.json()


        for clave, valor in registro.items():

            etiqueta = clave.replace(
                "_",
                " "
            ).title()


            print(
                f"{etiqueta}: {valor}"
            )


    else:

        print(
            "❌ Registro no encontrado."
        )



def modificar(recurso, campos, nombre):

    print(
        f"\n=== MODIFICAR {nombre.upper()} ==="
    )


    id = leer_valor(
        "ID",
        int
    )


    datos = leer_registro(campos)


    respuesta = put(
        f"{recurso}{id}",
        datos
    )


    if not verificar_respuesta(respuesta):

        return



    if respuesta.status_code == 200:


        print(
            "✅ Modificado correctamente."
        )


        registrar(
            USUARIO,
            f"Modificar {nombre}"
        )


    else:

        mostrar_error(respuesta)



def eliminar(recurso, nombre):

    print(
        f"\n=== ELIMINAR {nombre.upper()} ==="
    )


    id = leer_valor(
        "ID",
        int
    )


    respuesta = delete(
        f"{recurso}{id}"
    )


    if not verificar_respuesta(respuesta):

        return



    if respuesta.status_code == 200:


        print(
            "✅ Eliminado correctamente."
        )


        registrar(
            USUARIO,
            f"Eliminar {nombre}"
        )


    else:

        mostrar_error(respuesta)