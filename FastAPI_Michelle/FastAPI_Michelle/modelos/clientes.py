from pydantic import BaseModel
from typing import Optional

class Cliente(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str] = None