from pydantic import BaseModel

class Cliente(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str] = None