from pydantic import BaseModel

class MedicoCreate(BaseModel):
    nome: str
    crm: str
    especialidade_id: int

class MedicoOut(MedicoCreate):
    id: int

    class Config:
        orm_mode = True
