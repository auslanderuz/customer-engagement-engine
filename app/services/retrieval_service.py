from pathlib import Path
from qdrant_client import QdrantClient, models
from app.core.config import QDRANT_URL, QDRANT_COLLECTION
from app.services.embeddings_service import simple_text_embedding

client = QdrantClient(url=QDRANT_URL)

def ensure_collection():
    existing = [c.name for c in client.get_collections().collections]
    if QDRANT_COLLECTION not in existing:
        client.create_collection(
            collection_name=QDRANT_COLLECTION,
            vectors_config=models.VectorParams(size=8, distance=models.Distance.COSINE),
        )

def seed_knowledge():
    ensure_collection()
    doc = Path("app/data/knowledge/engagement_policy.txt").read_text()
    client.upsert(
        collection_name=QDRANT_COLLECTION,
        points=[
            models.PointStruct(
                id=1,
                vector=simple_text_embedding(doc),
                payload={
                    "text": doc,
                    "source": "engagement_policy.txt"
                }
            )
        ]
    )

def retrieve_policy_context(query: str) -> str:
    ensure_collection()
    results = client.query_points(
        collection_name=QDRANT_COLLECTION,
        query=simple_text_embedding(query),
        limit=1
    )
    if results.points:
        return results.points[0].payload.get("text", "")
    return ""
