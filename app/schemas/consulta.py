from pydantic import BaseModel
from datetime import date

class ConsultaCreate(BaseModel):
    data: date
    paciente_id: int
    medico_id: int
    observacoes: str

class ConsultaUpdate(BaseModel):
    data: date | None = None
    observacoes: str | None = None

class ConsultaOut(ConsultaCreate):
    id: int

    class Config:
        from_attributes = True
