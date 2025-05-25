from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from app.database import SessionLocal, get_db
from app.models.paciente import Paciente
from app.schemas.paciente import PacienteCreate, PacienteOut
from app.schemas.paciente import PacienteUpdate

router = APIRouter()

@router.post("/", response_model=PacienteOut)
def criar_paciente(paciente: PacienteCreate, db: Session = Depends(get_db)):
    novo_paciente = Paciente(**paciente.dict())
    db.add(novo_paciente)
    db.commit()
    db.refresh(novo_paciente)
    return novo_paciente

@router.get("/", response_model=list[PacienteOut])
def listar_pacientes(db: Session = Depends(get_db)):
    return db.query(Paciente).all()

@router.get("/{paciente_id}", response_model=PacienteOut)
def buscar_paciente(paciente_id: int, db: Session = Depends(get_db)):
    paciente = db.query(Paciente).filter(Paciente.id == paciente_id).first()
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente não encontrado")
    return paciente

@router.put("/{paciente_id}", response_model=PacienteOut)
def atualizar_paciente(paciente_id: int, paciente_update: PacienteUpdate, db: Session = Depends(get_db)):
    paciente = db.query(Paciente).filter(Paciente.id == paciente_id).first()
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente não encontrado")

    for key, value in paciente_update.dict(exclude_unset=True).items():
        setattr(paciente, key, value)

    db.commit()
    db.refresh(paciente)
    return paciente

@router.delete("/{paciente_id}", status_code=204)
def deletar_paciente(paciente_id: int, db: Session = Depends(get_db)):
    paciente = db.query(Paciente).filter(Paciente.id == paciente_id).first()
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente não encontrado")

    db.delete(paciente)
    db.commit()
    return