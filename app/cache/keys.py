def cache_key(namespace: str, entity: str, entity_id: str) -> str:
    return f"cache:{namespace}:{entity}:{entity_id}"

def lock_key(key: str) -> str:
    return f"lock:{key}"
