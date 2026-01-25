from app.cache.client import redis_client

INVALIDATION_CHANNEL = "cache_invalidate"

async def invalidate(key: str):
    await redis_client.redis.delete(key)
    await redis_client.redis.publish(INVALIDATION_CHANNEL, key)
