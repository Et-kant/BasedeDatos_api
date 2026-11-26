"""Env es llamado para la coleccion de claves"""
import os

from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.environ["MONGO_URI"]
MONGO_DB = os.getenv("MONGO_DB", "boleteria_db")

REDIS_HOST = os.environ["REDIS_HOST"]
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD")

CLAVE_REPORTE = "cache:reporte:recaudo_por_evento"   # formato tipo:entidad:id
TTL_REPORTE = 120                                      # segundos
