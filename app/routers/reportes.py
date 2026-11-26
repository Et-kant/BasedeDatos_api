"""reporte"""
import json

from fastapi import APIRouter

from app.config import CLAVE_REPORTE, TTL_REPORTE
from app.database import boletas, r

router = APIRouter(prefix="/reportes", tags=["reportes"])


@router.get("/recaudo-por-evento")
def reporte_recaudo_por_evento():
    """¿Cuánto dinero ha recaudado cada evento (boletas pagadas o usadas), de mayor a menor?"""
    # 1) buscar en Redis
    guardado = r.get(CLAVE_REPORTE)
    if guardado:
        return {"origen": "redis", "datos": json.loads(guardado)}

    # 2) no está: correr el pipeline en Mongo
    datos = list(boletas.aggregate([
        {"$match": {"estado": {"$in": ["pagada", "usada"]}}},
        {"$group": {"_id": "$evento.nombre", "recaudo": {"$sum": "$total"}, "boletas": {"$sum": "$cantidad"}}},
        {"$sort": {"recaudo": -1}},
        {"$project": {"_id": 0, "evento": "$_id", "recaudo": 1, "boletas": 1}},
    ]))

    # 3) guardar en Redis con tiempo de vida
    r.set(CLAVE_REPORTE, json.dumps(datos), ex=TTL_REPORTE)
    return {"origen": "mongo", "datos": datos}
