from bson import ObjectId
from fastapi import HTTPException


def a_object_id(id: str) -> ObjectId:
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="El id no tiene un formato válido")
    return ObjectId(id)


def limpiar(doc: dict) -> dict:
    doc["_id"] = str(doc["_id"])
    return doc
