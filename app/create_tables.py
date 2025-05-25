from app.database import Base, engine
from app.models import paciente, medico, especialidade, consulta

print("Criando as tabelas no banco de dados...")
Base.metadata.create_all(bind=engine)
print("Tabelas criadas com sucesso!")
