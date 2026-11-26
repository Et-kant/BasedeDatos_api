import redis
from pymongo import MongoClient

from app import config

mongo = MongoClient(config.MONGO_URI, tz_aware=True)
boletas = mongo[config.MONGO_DB]["boletas"]

r = redis.Redis(
    host=config.REDIS_HOST,
    port=config.REDIS_PORT,
    password=config.REDIS_PASSWORD,
    decode_responses=True,
)
