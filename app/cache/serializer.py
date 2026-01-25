import json

def serialize(data: dict) -> str:
    return json.dumps(data)

def deserialize(raw: str) -> dict:
    return json.loads(raw)
