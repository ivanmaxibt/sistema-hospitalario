from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

# Esquema Bearer
security = HTTPBearer()

# Token fijo (para el trabajo práctico)
TOKEN = "hospital2026"


def verificar_token(
    credenciales: HTTPAuthorizationCredentials = Depends(security)
):
    if credenciales.credentials != TOKEN:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido"
        )