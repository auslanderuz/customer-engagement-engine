def decide_engagement(customer: dict) -> dict:
    rationale = []

    digital_score = int(customer["digital_engagement_score"])
    spend_score = int(customer["spend_score"])
    last_engagement_days = int(customer["last_engagement_days"])
    risk_flag = int(customer["risk_flag"])
    preferred_channel = customer["preferred_channel"]
    segment = customer["segment"]
    product_type = customer["product_type"]

    target = True
    priority = "MEDIUM"
    message_theme = "General value reminder"
    send_window = "Next 3 days"
    recommended_channel = preferred_channel

    if risk_flag == 1:
        return {
            "customer_id": customer["customer_id"],
            "full_name": customer["full_name"],
            "target": False,
            "priority": "DO_NOT_CONTACT",
            "recommended_channel": "none",
            "message_theme": "Suppressed",
            "send_window": "Do not send",
            "rationale": ["Customer flagged for risk review; suppress outbound engagement."]
        }

    if digital_score >= 80:
        priority = "HIGH"
        rationale.append("High digital engagement score indicates strong likelihood of response.")

    if spend_score >= 85:
        priority = "HIGH"
        rationale.append("High spend score suggests strong customer value.")

    if last_engagement_days > 60:
        message_theme = "Reactivation offer"
        send_window = "Within 24 hours"
        rationale.append("Customer has not engaged recently; reactivation campaign recommended.")
    elif last_engagement_days <= 7:
        message_theme = "Cross-sell / upsell"
        send_window = "Next 24-48 hours"
        rationale.append("Recent engagement supports timely follow-up messaging.")
    else:
        message_theme = "Feature education"
        rationale.append("Moderate recency suggests nurture-style education messaging.")

    if segment == "Affluent":
        message_theme = "Premium benefits spotlight"
        rationale.append("Affluent segment aligns with premium product/value messaging.")

    if segment == "Small Business":
        message_theme = "Business efficiency / cash flow support"
        rationale.append("Small business segment aligns with operational value messaging.")

    if product_type == "Prepaid" and recommended_channel == "email":
        recommended_channel = "push"
        rationale.append("Prepaid users may respond better to mobile-first outreach.")

    if digital_score < 35:
        recommended_channel = "email"
        rationale.append("Lower digital engagement favors less intrusive channel strategy.")

    return {
        "customer_id": customer["customer_id"],
        "full_name": customer["full_name"],
        "target": target,
        "priority": priority,
        "recommended_channel": recommended_channel,
        "message_theme": message_theme,
        "send_window": send_window,
        "rationale": rationale
    }
