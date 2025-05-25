from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.medico import Medico
from app.schemas.medico import MedicoCreate, MedicoOut

router = APIRouter()

@router.post("/", response_model=MedicoOut)
def criar_medico(medico: MedicoCreate, db: Session = Depends(get_db)):
    novo = Medico(**medico.dict())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

@router.get("/", response_model=list[MedicoOut])
def listar_medicos(db: Session = Depends(get_db)):
    return db.query(Medico).all()
