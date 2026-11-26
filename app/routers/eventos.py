"""router para los eventos"""
from fastapi import APIRouter

from app.database import r

router = APIRouter(prefix="/eventos", tags=["eventos"])


@router.post("/{codigo}/visitas")
def registrar_visita(codigo: str):
    """Suma una visita a la página de un evento (INCR)."""
    return {"evento": codigo, "visitas": r.incr(f"visitas:evento:{codigo}")}


@router.get("/{codigo}/visitas")
def ver_visitas(codigo: str):
    return {"evento": codigo, "visitas": int(r.get(f"visitas:evento:{codigo}") or 0)}
