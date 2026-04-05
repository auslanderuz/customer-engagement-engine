import json
import redis
from app.core.config import REDIS_HOST, REDIS_PORT, REDIS_DB

client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    decode_responses=True,
)

def cache_decision(customer_id: str, decision: dict, ttl: int = 3600):
    client.setex(f"decision:{customer_id}", ttl, json.dumps(decision))

def get_cached_decision(customer_id: str):
    value = client.get(f"decision:{customer_id}")
    if value:
        return json.loads(value)
    return None
