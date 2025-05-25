from fastapi import FastAPI
from app.routers import paciente, medico, especialidade, consulta

app = FastAPI()

app.include_router(paciente.router, prefix="/pacientes", tags=["Pacientes"])
app.include_router(medico.router, prefix="/medicos", tags=["Médicos"])
app.include_router(especialidade.router, prefix="/especialidades", tags=["Especialidades"])
app.include_router(consulta.router, prefix="/consultas", tags=["Consultas"])

@app.get("/")
def read_root():
    return {"msg": "API de Agendamento Médico funcionando!"}
