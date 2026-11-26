"""manejo de cache redis """
from app.config import CLAVE_REPORTE
from app.database import r


def invalidar_cache() -> None:
    """Se llama en POST, PUT y DELETE: el reporte ya no está actualizado."""
    r.delete(CLAVE_REPORTE)
