from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.routers import paciente, medico, especialidade, consulta

app = FastAPI()

# Roteadores da API
app.include_router(paciente.router, prefix="/pacientes", tags=["Pacientes"])
app.include_router(medico.router, prefix="/medicos", tags=["Médicos"])
app.include_router(especialidade.router, prefix="/especialidades", tags=["Especialidades"])
app.include_router(consulta.router, prefix="/consultas", tags=["Consultas"])

# Servir arquivos estáticos (HTML, JS, CSS, etc.)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Página inicial com o formulário HTML
@app.get("/", response_class=FileResponse)
def carregar_formulario():
    return FileResponse("static/consulta.html")
