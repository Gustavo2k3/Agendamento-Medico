from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.consulta import Consulta
from app.schemas.consulta import ConsultaCreate, ConsultaOut

router = APIRouter()

@router.post("/", response_model=ConsultaOut)
def criar_consulta(consulta: ConsultaCreate, db: Session = Depends(get_db)):
    nova = Consulta(**consulta.dict())
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova

@router.get("/", response_model=list[ConsultaOut])
def listar_consultas(db: Session = Depends(get_db)):
    return db.query(Consulta).all()

@router.get("/{consulta_id}", response_model=ConsultaOut)
def buscar_consulta(consulta_id: int, db: Session = Depends(get_db)):
    consulta = db.query(Consulta).filter(Consulta.id == consulta_id).first()
    if not consulta:
        raise HTTPException(status_code=404, detail="Consulta não encontrada")
    return consulta
