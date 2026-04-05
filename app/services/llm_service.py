import ollama
from app.core.config import LLM_MODEL

def generate_explanation(decision: dict, policy_context: str) -> str:
    prompt = f"""
You are helping explain a customer engagement recommendation.

Policy context:
{policy_context}

Decision:
{decision}

Write a concise explanation for a product manager or marketing analyst.
"""
    response = ollama.chat(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]

def generate_message_copy(decision: dict) -> str:
    prompt = f"""
Create a short customer-facing outreach draft based on this decision:

{decision}

Keep it concise, friendly, and aligned to the recommended message theme.
"""
    response = ollama.chat(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]
