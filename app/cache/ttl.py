import time

def build_ttl_payload(data: dict, soft_ttl: int, hard_ttl: int):
    now = int(time.time())
    return {
        "data": data,
        "soft_expire": now + soft_ttl,
        "hard_expire": now + hard_ttl
    }

def is_soft_expired(payload: dict) -> bool:
    return int(time.time()) > payload["soft_expire"]
