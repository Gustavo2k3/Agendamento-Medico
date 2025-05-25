from pydantic import BaseModel
import datetime

class PacienteCreate(BaseModel):
    nome: str
    email: str
    telefone: str
    data_nascimento: datetime.date

class PacienteOut(PacienteCreate):
    id: int

    class Config:
        orm_mode = True