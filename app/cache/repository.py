import asyncio
from app.cache.client import redis_client
from app.cache.serializer import serialize, deserialize
from app.cache.locks import acquire_lock, release_lock

async def get_or_set(
    key: str,
    loader,
    ttl: int
):
    cached = await redis_client.redis.get(key)
    if cached:
        return deserialize(cached)

    if not await acquire_lock(key):
        await asyncio.sleep(0.05)
        cached = await redis_client.redis.get(key)
        return deserialize(cached) if cached else None

    try:
        data = await loader()
        await redis_client.redis.set(
            key,
            serialize(data),
            ex=ttl
        )
        return data
    finally:
        await release_lock(key)
