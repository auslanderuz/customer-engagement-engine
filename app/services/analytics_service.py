import pandas as pd
from app.core.database import get_connection
from app.services.data_loader import load_customers
from app.services.decision_engine import decide_engagement

def generate_all_decisions():
    df = load_customers()
    decisions = [decide_engagement(row.to_dict()) for _, row in df.iterrows()]
    return pd.DataFrame(decisions)

def get_customer_summary():
    df = load_customers()
    return {
        "total_customers": len(df),
        "avg_digital_engagement": round(df["digital_engagement_score"].mean(), 2),
        "avg_spend_score": round(df["spend_score"].mean(), 2),
        "suppressed_customers": int(df["risk_flag"].sum())
    }

def get_decision_summary():
    df = generate_all_decisions()
    return {
        "targetable_customers": int(df["target"].sum()),
        "high_priority_customers": int((df["priority"] == "HIGH").sum()),
        "do_not_contact": int((df["priority"] == "DO_NOT_CONTACT").sum()),
    }

def get_segment_distribution():
    df = load_customers()
    segment_counts = df["segment"].value_counts().reset_index()
    segment_counts.columns = ["segment", "count"]
    return segment_counts

def get_channel_distribution():
    df = generate_all_decisions()
    channel_counts = df["recommended_channel"].value_counts().reset_index()
    channel_counts.columns = ["channel", "count"]
    return channel_counts

def get_saved_decisions():
    conn = get_connection()
    try:
        return pd.read_sql_query("SELECT * FROM decisions ORDER BY created_at DESC", conn)
    finally:
        conn.close()

def get_campaign_outcomes():
    conn = get_connection()
    try:
        return pd.read_sql_query("SELECT * FROM campaign_outcomes ORDER BY created_at DESC", conn)
    finally:
        conn.close()
