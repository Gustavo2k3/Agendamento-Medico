from pydantic import BaseModel
import datetime

class PacienteCreate(BaseModel):
    nome: str
    email: str
    telefone: str
    data_nascimento: datetime.date

class PacienteUpdate(BaseModel):
    nome: str | None = None
    email: str | None = None
    telefone: str | None = None
    data_nascimento: datetime.date | None = None

class PacienteOut(BaseModel):
    id: int
    nome: str
    email: str
    telefone: str
    data_nascimento: datetime.date

    class Config:
        from_attributes = True