# app/main.py
from fastapi import FastAPI
from app.routers import paciente

app = FastAPI()

app.include_router(paciente.router, prefix="/pacientes", tags=["Pacientes"])
