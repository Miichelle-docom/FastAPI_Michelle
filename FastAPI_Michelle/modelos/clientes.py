from pydantic import BaseModel
from typing import Optional
from fastapi import FastAPI

class Cliente(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str] = None