from fastapi import APIRouter, HTTPException, Depends
from auth import verificar_token

from models import Medico
from storage import (
    cargar_json,
    guardar_json,
    obtener_por_id,
    eliminar_por_id
)

router = APIRouter(
    prefix="/medicos",
    tags=["Médicos"]
)

ARCHIVO = "medicos.json"


@router.get("/")
def listar_medicos():
    return cargar_json(ARCHIVO)


@router.get("/{id}")
def obtener_medico(id: int):

    medico = obtener_por_id(ARCHIVO, id)

    if medico is None:
        raise HTTPException(
            status_code=404,
            detail="Médico no encontrado"
        )

    return medico


@router.post("/", status_code=201)
def crear_medico(
    medico: Medico,
    _: None = Depends(verificar_token)
):

    medicos = cargar_json(ARCHIVO)

    if any(m["id"] == medico.id for m in medicos):

        raise HTTPException(
            status_code=400,
            detail="Ese ID ya existe"
        )

    medicos.append(medico.model_dump())

    guardar_json(ARCHIVO, medicos)

    return {
        "mensaje": "Médico creado correctamente",
        "medico": medico
    }


@router.put("/{id}")
def modificar_medico(
    id: int,
    medico: Medico,
    _: None = Depends(verificar_token)
):

    medicos = cargar_json(ARCHIVO)

    for indice, m in enumerate(medicos):

        if m["id"] == id:

            medicos[indice] = medico.model_dump()

            guardar_json(ARCHIVO, medicos)

            return {
                "mensaje": "Médico actualizado"
            }

    raise HTTPException(
        status_code=404,
        detail="Médico no encontrado"
    )


@router.delete("/{id}")
def borrar_medico(
    id: int,
    _: None = Depends(verificar_token)
):

    if eliminar_por_id(ARCHIVO, id):

        return {
            "mensaje": "Médico eliminado"
        }

    raise HTTPException(
        status_code=404,
        detail="Médico no encontrado"
    )