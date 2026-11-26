"""Punto de entrada: crea la app y registra los routers."""
from fastapi import FastAPI

from app.routers import boletas, eventos, reportes, salud

app = FastAPI(title="API de Boletería · MongoDB + Redis")

app.include_router(salud.router)
app.include_router(boletas.router)
app.include_router(reportes.router)
app.include_router(eventos.router)
