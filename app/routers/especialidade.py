from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.especialidade import Especialidade
from app.schemas.especialidade import EspecialidadeCreate, EspecialidadeOut, EspecialidadeUpdate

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

@router.put("/{especialidade_id}", response_model=EspecialidadeOut)
def atualizar_especialidade(especialidade_id: int, update: EspecialidadeUpdate, db: Session = Depends(get_db)):
    especialidade = db.query(Especialidade).filter(Especialidade.id == especialidade_id).first()
    if not especialidade:
        raise HTTPException(status_code=404, detail="Especialidade não encontrada")

    for key, value in update.dict(exclude_unset=True).items():
        setattr(especialidade, key, value)

    db.commit()
    db.refresh(especialidade)
    return especialidade

@router.delete("/{especialidade_id}", status_code=204)
def deletar_especialidade(especialidade_id: int, db: Session = Depends(get_db)):
    especialidade = db.query(Especialidade).filter(Especialidade.id == especialidade_id).first()
    if not especialidade:
        raise HTTPException(status_code=404, detail="Especialidade não encontrada")

    db.delete(especialidade)
    db.commit()
