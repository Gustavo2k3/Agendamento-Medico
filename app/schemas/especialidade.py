from pydantic import BaseModel

class EspecialidadeCreate(BaseModel):
    nome: str

class EspecialidadeUpdate(BaseModel):
    nome: str | None = None

class EspecialidadeOut(EspecialidadeCreate):
    id: int

    class Config:
        from_attributes = True
