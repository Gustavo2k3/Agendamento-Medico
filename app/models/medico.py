from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Medico(Base):
    __tablename__ = "medico"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    crm = Column(String, nullable=False)
    especialidade_id = Column(Integer, ForeignKey("especialidade.id"), nullable=False)
