from app.cache.client import redis_client
from app.cache.keys import lock_key

LOCK_TTL = 5

async def acquire_lock(key: str) -> bool:
    return await redis_client.redis.set(
        lock_key(key),
        "1",
        nx=True,
        ex=LOCK_TTL
    )

async def release_lock(key: str):
    await redis_client.redis.delete(lock_key(key))
