"""1. CRUD de boletas en MongoDB."""
from datetime import datetime, timezone
from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.database import boletas
from app.models.boleta import BoletaIn, BoletaUpdate
from app.utils.cache import invalidar_cache
from app.utils.mongo import a_object_id, limpiar

router = APIRouter(prefix="/boletas", tags=["boletas"])


@router.get("")
def listar_boletas(
    estado: Optional[str] = None,
    ciudad: Optional[str] = Query(default=None, description="Ciudad del evento"),
    limite: int = Query(default=10, ge=1, le=100),
):
    filtro = {}
    if estado:
        filtro["estado"] = estado
    if ciudad:
        filtro["evento.ciudad"] = ciudad
    return [limpiar(d) for d in boletas.find(filtro).limit(limite)]


@router.get("/{id}")
def obtener_boleta(id: str):
    doc = boletas.find_one({"_id": a_object_id(id)})
    if doc is None:
        raise HTTPException(status_code=404, detail="Boleta no encontrada")
    return limpiar(doc)


@router.post("", status_code=201)
def crear_boleta(boleta: BoletaIn):
    doc = boleta.model_dump()
    doc["total"] = doc["precio_unitario"] * doc["cantidad"]
    doc["fecha_compra"] = datetime.now(timezone.utc)
    doc["_id"] = boletas.insert_one(doc).inserted_id
    invalidar_cache()
    return limpiar(doc)


@router.put("/{id}")
def actualizar_boleta(id: str, cambios: BoletaUpdate):
    oid = a_object_id(id)
    doc = boletas.find_one({"_id": oid})
    if doc is None:
        raise HTTPException(status_code=404, detail="Boleta no encontrada")

    datos = cambios.model_dump(exclude_none=True)
    if not datos:
        raise HTTPException(status_code=400, detail="No se envió ningún campo para actualizar")

    # si cambia el precio o la cantidad, se recalcula el total
    precio = datos.get("precio_unitario", doc["precio_unitario"])
    cantidad = datos.get("cantidad", doc["cantidad"])
    datos["total"] = precio * cantidad

    boletas.update_one({"_id": oid}, {"$set": datos})
    invalidar_cache()
    return limpiar(boletas.find_one({"_id": oid}))


@router.delete("/{id}")
def borrar_boleta(id: str):
    if boletas.delete_one({"_id": a_object_id(id)}).deleted_count == 0:
        raise HTTPException(status_code=404, detail="Boleta no encontrada")
    invalidar_cache()
    return {"mensaje": "Boleta eliminada"}
