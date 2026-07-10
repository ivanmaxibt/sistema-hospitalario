import requests
from config import BASE_URL, TOKEN


HEADERS = {
    "Authorization": f"Bearer {TOKEN}"
}



def get(endpoint):

    try:

        return requests.get(
            BASE_URL + endpoint,
            timeout=5
        )


    except requests.exceptions.ConnectionError:

        print(
            "❌ No se pudo conectar con la API"
        )

        return None



def post(endpoint, datos):

    try:

        return requests.post(
            BASE_URL + endpoint,
            json=datos,
            headers=HEADERS,
            timeout=5
        )


    except requests.exceptions.ConnectionError:

        print(
            "❌ No se pudo conectar con la API"
        )

        return None



def put(endpoint, datos):

    try:

        return requests.put(
            BASE_URL + endpoint,
            json=datos,
            headers=HEADERS,
            timeout=5
        )


    except requests.exceptions.ConnectionError:

        print(
            "❌ No se pudo conectar con la API"
        )

        return None



def delete(endpoint):

    try:

        return requests.delete(
            BASE_URL + endpoint,
            headers=HEADERS,
            timeout=5
        )


    except requests.exceptions.ConnectionError:

        print(
            "❌ No se pudo conectar con la API"
        )

        return None
def verificar_conexion():

    try:

        respuesta = requests.get(
            BASE_URL,
            timeout=3
        )

        return respuesta.status_code == 200


    except requests.exceptions.ConnectionError:

        return False