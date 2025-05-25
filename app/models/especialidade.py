from sqlalchemy import Column, Integer, String
from app.database import Base

class Especialidade(Base):
    __tablename__ = "especialidade"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
