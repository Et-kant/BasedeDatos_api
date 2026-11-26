"""models para cada estado de la boleta, con esto manejamos los datos como objetos """
from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field

Estado = Literal["reservada", "pagada", "usada", "cancelada"]
MetodoPago = Literal["tarjeta", "nequi", "pse", "efectivo"]


class Evento(BaseModel):
    codigo: str
    nombre: str
    categoria: str
    ciudad: str
    recinto: str
    fecha: datetime


class Comprador(BaseModel):
    nombre: str
    documento: str
    edad: int
    ciudad: str


class BoletaIn(BaseModel):
    codigo: str
    evento: Evento
    localidad: str
    precio_unitario: int = Field(gt=0)
    cantidad: int = Field(ge=1)
    estado: Estado
    metodo_pago: MetodoPago
    comprador: Comprador


class BoletaUpdate(BaseModel):
    """Todos opcionales: se actualizan solo los campos que se envíen."""
    localidad: Optional[str] = None
    precio_unitario: Optional[int] = Field(default=None, gt=0)
    cantidad: Optional[int] = Field(default=None, ge=1)
    estado: Optional[Estado] = None
    metodo_pago: Optional[MetodoPago] = None
