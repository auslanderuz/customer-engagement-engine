from fastapi import FastAPI, HTTPException
from app.core.config import APP_NAME
from app.services.data_loader import load_customers, get_customer
from app.services.decision_engine import decide_engagement
from app.services.analytics_service import (
    generate_all_decisions,
    get_customer_summary,
    get_decision_summary,
    get_segment_distribution,
    get_channel_distribution,
    get_saved_decisions,
    get_campaign_outcomes,
)
from app.services.campaign_service import save_decision
from app.services.langgraph_flow import run_engagement_flow

app = FastAPI(title=APP_NAME)

@app.get("/")
def root():
    return {"message": APP_NAME, "status": "ok"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/customers")
def customers():
    return load_customers().to_dict(orient="records")

@app.get("/decision/{customer_id}")
def decision(customer_id: str):
    customer = get_customer(customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return decide_engagement(customer)

@app.post("/decision/{customer_id}/save")
def decision_and_save(customer_id: str):
    customer = get_customer(customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    decision = decide_engagement(customer)
    save_decision(decision)
    return {"status": "saved", "decision": decision}

@app.get("/analytics/decisions")
def analytics_decisions():
    return generate_all_decisions().to_dict(orient="records")

@app.get("/analytics/customer-summary")
def analytics_customer_summary():
    return get_customer_summary()

@app.get("/analytics/decision-summary")
def analytics_decision_summary():
    return get_decision_summary()

@app.get("/analytics/segments")
def analytics_segments():
    return get_segment_distribution().to_dict(orient="records")

@app.get("/analytics/channels")
def analytics_channels():
    return get_channel_distribution().to_dict(orient="records")

@app.get("/analytics/saved-decisions")
def analytics_saved_decisions():
    return get_saved_decisions().to_dict(orient="records")

@app.get("/analytics/campaign-outcomes")
def analytics_campaign_results():
    return get_campaign_outcomes().to_dict(orient="records")

@app.get("/agentic-decision/{customer_id}")
def agentic_decision(customer_id: str):
    customer = get_customer(customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return run_engagement_flow(customer)
