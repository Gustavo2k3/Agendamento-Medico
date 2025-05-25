from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.especialidade import Especialidade
from app.schemas.especialidade import EspecialidadeCreate, EspecialidadeOut

router = APIRouter()

@router.post("/", response_model=EspecialidadeOut)
def criar_especialidade(especialidade: EspecialidadeCreate, db: Session = Depends(get_db)):
    nova = Especialidade(**especialidade.dict())
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova

@router.get("/", response_model=list[EspecialidadeOut])
def listar_especialidades(db: Session = Depends(get_db)):
    return db.query(Especialidade).all()
