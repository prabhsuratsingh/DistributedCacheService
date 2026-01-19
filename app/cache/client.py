import redis.asyncio as redis
from app.core.config import settings

class RedisClient:
    def __init__(self):
        self.redis = None

    async def connect(self):
        self.redis = redis.from_url(
            settings.redis_url,
            decode_responses=True
        )

    async def close(self):
        if self.redis:
            await self.redis.close()

redis_client = RedisClient()
