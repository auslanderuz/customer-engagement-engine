from typing import TypedDict, Any
from langgraph.graph import StateGraph, END

from app.services.decision_engine import decide_engagement
from app.services.retrieval_service import retrieve_policy_context
from app.services.llm_service import generate_explanation, generate_message_copy
from app.services.redis_service import cache_decision

class EngagementState(TypedDict, total=False):
    customer: dict
    decision: dict
    policy_context: str
    llm_explanation: str
    message_copy: str

def rule_decision_node(state: EngagementState) -> EngagementState:
    customer = state["customer"]
    decision = decide_engagement(customer)
    return {"decision": decision}

def retrieval_node(state: EngagementState) -> EngagementState:
    customer = state["customer"]
    query = f"{customer['segment']} {customer['product_type']} engagement guidance"
    context = retrieve_policy_context(query)
    return {"policy_context": context}

def explanation_node(state: EngagementState) -> EngagementState:
    explanation = generate_explanation(state["decision"], state.get("policy_context", ""))
    return {"llm_explanation": explanation}

def message_node(state: EngagementState) -> EngagementState:
    if not state["decision"]["target"]:
        return {"message_copy": "Suppressed - no message generated"}
    return {"message_copy": generate_message_copy(state["decision"])}

def cache_node(state: EngagementState) -> EngagementState:
    final = {
        **state["decision"],
        "policy_context": state.get("policy_context", ""),
        "llm_explanation": state.get("llm_explanation", ""),
        "message_copy": state.get("message_copy", "")
    }
    cache_decision(state["customer"]["customer_id"], final)
    return {}

graph = StateGraph(EngagementState)
graph.add_node("rule_decision", rule_decision_node)
graph.add_node("retrieval", retrieval_node)
graph.add_node("explanation", explanation_node)
graph.add_node("message", message_node)
graph.add_node("cache", cache_node)

graph.set_entry_point("rule_decision")
graph.add_edge("rule_decision", "retrieval")
graph.add_edge("retrieval", "explanation")
graph.add_edge("explanation", "message")
graph.add_edge("message", "cache")
graph.add_edge("cache", END)

compiled_graph = graph.compile()

def run_engagement_flow(customer: dict) -> dict:
    result = compiled_graph.invoke({"customer": customer})
    return {
        **result["decision"],
        "policy_context": result.get("policy_context", ""),
        "llm_explanation": result.get("llm_explanation", ""),
        "message_copy": result.get("message_copy", "")
    }
