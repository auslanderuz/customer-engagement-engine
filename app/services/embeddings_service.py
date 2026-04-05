"""
Embeddings Service

Provides a unified interface for generating vector embeddings.

Supports:
1. Simple deterministic embedding (always available, no dependencies)
2. Optional Ollama-based embeddings (better quality, requires running Ollama)

You can switch between methods without changing the rest of the code.
"""

from typing import List
import requests
from app.core.config import OLLAMA_BASE_URL

# =========================================
# 1. SIMPLE EMBEDDING (DEFAULT / FALLBACK)
# =========================================

def simple_text_embedding(text: str, dim: int = 8) -> List[float]:
    """
    Lightweight deterministic embedding.
    No external dependencies.
    Not semantically meaningful but works for pipeline validation.
    """
    values = [0.0] * dim

    for i, ch in enumerate(text.encode("utf-8")):
        values[i % dim] += (ch % 31) / 31.0

    # Normalize (optional but helpful)
    norm = sum(v * v for v in values) ** 0.5
    if norm > 0:
        values = [v / norm for v in values]

    return values


# =========================================
# 2. OLLAMA EMBEDDING (OPTIONAL UPGRADE)
# =========================================

def ollama_text_embedding(text: str, model: str = "nomic-embed-text") -> List[float]:
    """
    Uses Ollama embedding endpoint.

    Requires:
    - Ollama running locally
    - Model pulled: `ollama pull nomic-embed-text`
    """

    url = f"{OLLAMA_BASE_URL}/api/embeddings"

    try:
        response = requests.post(
            url,
            json={
                "model": model,
                "prompt": text
            },
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        return data.get("embedding", [])

    except Exception as e:
        print(f"[WARN] Ollama embedding failed, falling back to simple embedding: {e}")
        return simple_text_embedding(text)


# =========================================
# 3. MAIN INTERFACE (USED BY YOUR APP)
# =========================================

def get_embedding(text: str, method: str = "simple") -> List[float]:
    """
    Unified embedding interface.

    method:
    - "simple" → always works
    - "ollama" → uses local embedding model
    """

    if method == "ollama":
        return ollama_text_embedding(text)

    return simple_text_embedding(text)


# =========================================
# 4. QUICK TEST (OPTIONAL)
# =========================================

if __name__ == "__main__":
    sample = "Customer engagement policy for affluent segment"
    print("Simple embedding:", get_embedding(sample))
    print("Ollama embedding:", get_embedding(sample, method="ollama"))
