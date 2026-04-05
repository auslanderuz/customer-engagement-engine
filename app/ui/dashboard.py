import requests
import pandas as pd
import streamlit as st

API_BASE = "http://localhost:8000"

st.set_page_config(page_title="Customer Engagement Decision Engine", layout="wide")
st.title("Customer Engagement Decision Engine")
st.write("Single-architecture Phase 3 build: dashboard, API, retrieval, orchestration, cache, and local LLM.")

@st.cache_data
def fetch_json(path: str):
    response = requests.get(f"{API_BASE}{path}", timeout=120)
    response.raise_for_status()
    return response.json()

try:
    customers = pd.DataFrame(fetch_json("/customers"))
    customer_summary = fetch_json("/analytics/customer-summary")
    decision_summary = fetch_json("/analytics/decision-summary")
    segments = pd.DataFrame(fetch_json("/analytics/segments"))
    channels = pd.DataFrame(fetch_json("/analytics/channels"))
    saved_decisions = pd.DataFrame(fetch_json("/analytics/saved-decisions"))

    tab1, tab2, tab3 = st.tabs(["Overview", "Decision Studio", "Saved Decisions"])

    with tab1:
        a, b, c, d = st.columns(4)
        a.metric("Total Customers", customer_summary["total_customers"])
        b.metric("Avg Digital Engagement", customer_summary["avg_digital_engagement"])
        c.metric("Avg Spend Score", customer_summary["avg_spend_score"])
        d.metric("Suppressed Customers", customer_summary["suppressed_customers"])

        e, f, g = st.columns(3)
        e.metric("Targetable", decision_summary["targetable_customers"])
        f.metric("High Priority", decision_summary["high_priority_customers"])
        g.metric("Do Not Contact", decision_summary["do_not_contact"])

        st.subheader("Customer Dataset")
        st.dataframe(customers, use_container_width=True)

        left, right = st.columns(2)
        with left:
            st.subheader("Customers by Segment")
            if not segments.empty and "segment" in segments.columns and "count" in segments.columns:
                st.bar_chart(segments.set_index("segment"))
        with right:
            st.subheader("Recommended Channel Mix")
            if not channels.empty and "channel" in channels.columns and "count" in channels.columns:
                st.bar_chart(channels.set_index("channel"))

    with tab2:
        customer_ids = customers["customer_id"].tolist()
        selected_customer = st.selectbox("Select customer", customer_ids)

        if st.button("Generate Agentic Decision"):
            result = fetch_json(f"/agentic-decision/{selected_customer}")

            x, y, z = st.columns(3)
            x.metric("Target", str(result["target"]))
            y.metric("Priority", result["priority"])
            z.metric("Channel", result["recommended_channel"])

            st.write(f"**Customer:** {result['full_name']}")
            st.write(f"**Message Theme:** {result['message_theme']}")
            st.write(f"**Send Window:** {result['send_window']}")

            st.write("**Rationale**")
            for item in result["rationale"]:
                st.write(f"- {item}")

            st.write("**Retrieved Policy Context**")
            st.write(result.get("policy_context", ""))

            st.write("**LLM Explanation**")
            st.write(result.get("llm_explanation", ""))

            st.write("**Suggested Outreach Copy**")
            st.code(result.get("message_copy", ""))

        if st.button("Generate and Save Agentic Decision"):
            response = requests.post(f"{API_BASE}/agentic-decision/{selected_customer}/save", timeout=120)
            response.raise_for_status()
            st.success("Decision saved. Refresh the Saved Decisions tab.")

    with tab3:
        st.subheader("Saved Decisions")
        st.dataframe(saved_decisions, use_container_width=True)

except Exception as e:
    st.error(f"Unable to load dashboard data: {e}")
