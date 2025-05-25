from pydantic import BaseModel

class EspecialidadeCreate(BaseModel):
    nome: str

class EspecialidadeOut(EspecialidadeCreate):
    id: int

    class Config:
        orm_mode = True
