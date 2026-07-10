from fastapi import FastAPI
from pacientes import router as pacientes_router
from medicos import router as medicos_router
from internaciones import router as internaciones_router

app = FastAPI(
    title="Sistema Hospitalario",
    version="1.0"
)

app.include_router(pacientes_router)
app.include_router(medicos_router)
app.include_router(internaciones_router)

@app.get("/")
def inicio():
    return {
        "mensaje": "Sistema Hospitalario"
    }