from sqlalchemy import Column, Integer, Date, Text, ForeignKey
from app.database import Base

class Consulta(Base):
    __tablename__ = "consulta"
    id = Column(Integer, primary_key=True, index=True)
    data = Column(Date, nullable=False)
    paciente_id = Column(Integer, ForeignKey("paciente.id"), nullable=False)
    medico_id = Column(Integer, ForeignKey("medico.id"), nullable=False)
    observacoes = Column(Text)
