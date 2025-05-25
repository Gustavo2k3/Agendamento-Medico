from pydantic import BaseModel
import datetime

class MedicoCreate(BaseModel):
    nome: str
    crm: str
    especialidade_id: int

class MedicoUpdate(BaseModel):
    nome: str | None = None
    crm: str | None = None

class MedicoOut(MedicoCreate):
    id: int
    nome: str
    crm: str

    class Config:
        from_attributes = True
