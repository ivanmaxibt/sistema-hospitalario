from fastapi import APIRouter, HTTPException, Depends
from auth import verificar_token
from models import Paciente
from storage import cargar_json, guardar_json

router = APIRouter(
    prefix="/pacientes",
    tags=["Pacientes"]
)

ARCHIVO = "pacientes.json"


@router.get("/")
def listar_pacientes():
    """
    Devuelve todos los pacientes
    """
    return cargar_json(ARCHIVO)


@router.get("/{id}")
def obtener_paciente(id: int):

    pacientes = cargar_json(ARCHIVO)

    paciente = next(
        (p for p in pacientes if p["id"] == id),
        None
    )

    if paciente is None:
        raise HTTPException(
            status_code=404,
            detail="Paciente no encontrado"
        )

    return paciente


@router.post("/", status_code=201)
def crear_paciente(
    paciente: Paciente,
    _: None = Depends(verificar_token)
):

    pacientes = cargar_json(ARCHIVO)

    if any(p["id"] == paciente.id for p in pacientes):
        raise HTTPException(
            status_code=400,
            detail="Ya existe un paciente con ese ID"
        )

    pacientes.append(paciente.model_dump())

    guardar_json(ARCHIVO, pacientes)

    return {
        "mensaje": "Paciente creado correctamente",
        "paciente": paciente
    }


@router.put("/{id}")
def modificar_paciente(
    id: int,
    paciente: Paciente,
    _: None = Depends(verificar_token)
):

    pacientes = cargar_json(ARCHIVO)

    for indice, p in enumerate(pacientes):

        if p["id"] == id:

            pacientes[indice] = paciente.model_dump()

            guardar_json(ARCHIVO, pacientes)

            return {
                "mensaje": "Paciente actualizado correctamente"
            }

    raise HTTPException(
        status_code=404,
        detail="Paciente no encontrado"
    )


@router.delete("/{id}")
def eliminar_paciente(
    id: int,
    _: None = Depends(verificar_token)
):

    pacientes = cargar_json(ARCHIVO)

    for paciente in pacientes:

        if paciente["id"] == id:

            pacientes.remove(paciente)

            guardar_json(ARCHIVO, pacientes)

            return {
                "mensaje": "Paciente eliminado correctamente"
            }

    raise HTTPException(
        status_code=404,
        detail="Paciente no encontrado"
    )