from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.medico import Medico
from app.schemas.medico import MedicoCreate, MedicoOut, MedicoUpdate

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

@router.put("/{medico_id}", response_model=MedicoOut)
def atualizar_medico(medico_id: int, medico_update: MedicoUpdate, db: Session = Depends(get_db)):
    medico = db.query(Medico).filter(Medico.id == medico_id).first()
    if not medico:
        raise HTTPException(status_code=404, detail="Médico não encontrado")

    for key, value in medico_update.dict(exclude_unset=True).items():
        setattr(medico, key, value)

    db.commit()
    db.refresh(medico)
    return medico

@router.delete("/{medico_id}", status_code=204)
def deletar_medico(medico_id: int, db: Session = Depends(get_db)):
    medico = db.query(Medico).filter(Medico.id == medico_id).first()
    if not medico:
        raise HTTPException(status_code=404, detail="Médico não encontrado")

    db.delete(medico)
    db.commit()
