from fastapi import APIRouter, HTTPException, Depends
from auth import verificar_token

from models import Internacion
from storage import (
    cargar_json,
    guardar_json,
    obtener_por_id,
    eliminar_por_id
)

router = APIRouter(
    prefix="/internaciones",
    tags=["Internaciones"]
)

ARCHIVO = "internaciones.json"


@router.get("/")
def listar_internaciones():
    return cargar_json(ARCHIVO)


@router.get("/{id}")
def obtener_internacion(id: int):

    internacion = obtener_por_id(ARCHIVO, id)

    if internacion is None:
        raise HTTPException(
            status_code=404,
            detail="Internación no encontrada"
        )

    return internacion


@router.post("/", status_code=201)
def crear_internacion(
    internacion: Internacion,
    _: None = Depends(verificar_token)
):

    internaciones = cargar_json(ARCHIVO)

    if any(i["id"] == internacion.id for i in internaciones):
        raise HTTPException(
            status_code=400,
            detail="Ya existe una internación con ese ID"
        )

    # Validar paciente
    paciente = obtener_por_id("pacientes.json", internacion.paciente_id)

    if paciente is None:
        raise HTTPException(
            status_code=400,
            detail="El paciente no existe"
        )

    # Validar médico
    medico = obtener_por_id("medicos.json", internacion.medico_id)

    if medico is None:
        raise HTTPException(
            status_code=400,
            detail="El médico no existe"
        )

    internaciones.append(internacion.model_dump())

    guardar_json(ARCHIVO, internaciones)

    return {
        "mensaje": "Internación creada correctamente",
        "internacion": internacion
    }


@router.put("/{id}")
def modificar_internacion(
    id: int,
    internacion: Internacion,
    _: None = Depends(verificar_token)
):
    
    internaciones = cargar_json(ARCHIVO)

    paciente = obtener_por_id("pacientes.json", internacion.paciente_id)

    if paciente is None:
        raise HTTPException(
            status_code=400,
            detail="El paciente no existe"
        )

    medico = obtener_por_id("medicos.json", internacion.medico_id)

    if medico is None:
        raise HTTPException(
            status_code=400,
            detail="El médico no existe"
        )

    for indice, i in enumerate(internaciones):

        if i["id"] == id:

            internaciones[indice] = internacion.model_dump()

            guardar_json(ARCHIVO, internaciones)

            return {
                "mensaje": "Internación actualizada"
            }

    raise HTTPException(
        status_code=404,
        detail="Internación no encontrada"
    )


@router.delete("/{id}")
def eliminar_internacion(
    id: int,
    _: None = Depends(verificar_token)
):

    if eliminar_por_id(ARCHIVO, id):

        return {
            "mensaje": "Internación eliminada"
        }

    raise HTTPException(
        status_code=404,
        detail="Internación no encontrada"
    )