from pydantic import BaseModel
from datetime import datetime

class ConsultaCreate(BaseModel):
    data: datetime
    paciente_id: int
    medico_id: int
    observacoes: str

class ConsultaUpdate(BaseModel):
    data: datetime | None = None
    observacoes: str | None = None

class ConsultaOut(ConsultaCreate):
    id: int

    class Config:
        from_attributes = True
