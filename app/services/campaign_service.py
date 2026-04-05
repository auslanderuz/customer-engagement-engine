import json
from app.core.database import get_connection

def save_decision(decision: dict):
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO decisions
            (customer_id, full_name, target, priority, recommended_channel, message_theme, send_window, rationale)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                decision["customer_id"],
                decision["full_name"],
                int(decision["target"]),
                decision["priority"],
                decision["recommended_channel"],
                decision["message_theme"],
                decision["send_window"],
                json.dumps(decision["rationale"])
            )
        )
        conn.commit()
    finally:
        conn.close()

def save_campaign_outcome(outcome: dict):
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO campaign_outcomes
            (customer_id, campaign_name, channel, sent, opened, clicked, converted)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                outcome["customer_id"],
                outcome["campaign_name"],
                outcome["channel"],
                int(outcome["sent"]),
                int(outcome["opened"]),
                int(outcome["clicked"]),
                int(outcome["converted"])
            )
        )
        conn.commit()
    finally:
        conn.close()
