# Customer Engagement Decision Engine

A local-first, agentic AI project that simulates how an organization can decide:

- which customers to target
- what message theme to send
- which channel to use
- when to send it
- how to explain and persist those decisions

This project was designed to feel relevant to **customer engagement**, **direct marketing**, **decision systems**, and **GenAI-enabled product workflows** in environments where **explainability** and **operational clarity** matter.

---

## Why I built this

I wanted to build something more realistic than a simple chatbot or isolated model demo.

Instead of focusing only on model output, this project focuses on **system design**:

- rules-based decisioning
- API-driven architecture
- dashboard-driven visibility
- retrieval-backed policy context
- local LLM-generated explanations
- modular orchestration that can evolve into a more agentic workflow

This makes the project relevant to roles spanning:

- Technical Product Management
- Technical Program Management
- AI Platform / GenAI Delivery
- Customer Engagement / Direct Marketing systems
- Regulated or explainability-sensitive environments

---

## Core capabilities

The system can:

- load mock customer engagement data
- recommend whether a customer should be targeted
- assign a priority level
- recommend a channel
- recommend a message theme
- recommend a send window
- retrieve policy context from a vector store
- generate an explanation using a local LLM
- generate suggested outreach copy
- persist decisions to SQLite
- display decisions and analytics in Streamlit

---

## Architecture overview

### Main components

- **Streamlit**
  - unified product-style dashboard
  - decision studio
  - saved decision review
  - summary analytics

- **FastAPI**
  - backend API layer
  - customer retrieval
  - agentic decision endpoints
  - analytics endpoints

- **SQLite**
  - persistent storage for saved decisions
  - local development-friendly database

- **Redis**
  - short-lived cache for customer decision results
  - placeholder for transient workflow state

- **Qdrant**
  - vector store for policy / knowledge retrieval
  - currently seeded with a customer engagement policy document

- **LangGraph**
  - orchestration layer for multi-step workflow execution

- **Ollama**
  - local LLM runtime for:
    - explanation generation
    - outreach message drafting

---

## High-level workflow

The system follows a layered workflow:

1. Load customer data
2. Apply rules-based engagement logic
3. Retrieve policy context
4. Generate an explanation
5. Generate message copy
6. Cache the result
7. Optionally persist the final decision
8. Surface results in Streamlit

---

## Example decision flow

For a selected customer, the system can determine:

- **Target:** `True` or `False`
- **Priority:** `HIGH`, `MEDIUM`, or `DO_NOT_CONTACT`
- **Recommended Channel:** `email`, `sms`, `push`, or `none`
- **Message Theme:** e.g. premium benefits, reactivation offer, business efficiency
- **Send Window:** e.g. next 24–48 hours
- **Rationale:** explanation of decision logic
- **Policy Context:** retrieved guidance from knowledge store
- **LLM Explanation:** analyst/product-friendly explanation
- **Suggested Outreach Copy:** draft customer-facing message

---

## Repository structure

```text
customer-engagement-engine/
├── .venv/
├── .env
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── app/
│   ├── api/
│   │   └── main.py
│   ├── core/
│   │   ├── config.py
│   │   └── database.py
│   ├── data/
│   │   ├── customers.csv
│   │   └── knowledge/
│   │       └── engagement_policy.txt
│   ├── db/
│   │   ├── init_db.py
│   │   └── schema.sql
│   ├── models/
│   │   └── schemas.py
│   ├── services/
│   │   ├── analytics_service.py
│   │   ├── campaign_service.py
│   │   ├── data_loader.py
│   │   ├── decision_engine.py
│   │   ├── embeddings_service.py
│   │   ├── langgraph_flow.py
│   │   ├── llm_service.py
│   │   ├── redis_service.py
│   │   └── retrieval_service.py
│   └── ui/
│       └── dashboard.py
├── scripts/
│   ├── start_api.sh
│   ├── start_qdrant.sh
│   ├── start_ui.sh
│   └── stop_ports.sh
└── .streamlit/
    └── config.toml
