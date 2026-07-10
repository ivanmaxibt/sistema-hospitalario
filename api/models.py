from pydantic import BaseModel, Field


class Paciente(BaseModel):
    id: int
    dni: str = Field(..., min_length=7, max_length=10)
    nombre: str = Field(..., min_length=2)
    apellido: str = Field(..., min_length=2)
    edad: int = Field(..., gt=0, lt=120)
    telefono: str
    obra_social: str


class Medico(BaseModel):
    id: int
    matricula: str = Field(..., min_length=3)
    nombre: str = Field(..., min_length=2)
    apellido: str = Field(..., min_length=2)
    especialidad: str = Field(...,min_length=3)
    telefono: str


class Internacion(BaseModel):
    id: int
    paciente_id: int
    medico_id: int
    fecha_ingreso: str
    diagnostico: str
    habitacion: int = Field(..., gt=0)
    estado: str