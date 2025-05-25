from sqlalchemy import Column, Integer, String, Date
from app.database import Base

class Paciente(Base):
    __tablename__ = "paciente"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, nullable=False)
    telefone = Column(String, nullable=False)
    data_nascimento = Column(Date, nullable=False)