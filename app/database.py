from motor.motor_asyncio import AsyncIOMotorClient

from app.config import MONGO_URL, MONGO_DATABASE, MONGO_COLLECTION


client = AsyncIOMotorClient(MONGO_URL)

database = client[MONGO_DATABASE]

pedidos_collection = database[MONGO_COLLECTION]