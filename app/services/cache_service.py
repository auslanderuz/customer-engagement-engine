import json
import redis
from app.core.config import REDIS_HOST, REDIS_PORT

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

def cache_decision(customer_id: str, payload: dict, ttl: int = 3600):
    r.setex(f"decision:{customer_id}", ttl, json.dumps(payload))

def get_cached_decision(customer_id: str):
    raw = r.get(f"decision:{customer_id}")
    if not raw:
        return None
    return json.loads(raw)
