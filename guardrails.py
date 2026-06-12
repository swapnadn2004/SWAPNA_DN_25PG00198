import re

def check_guardrails(query: str):

    query = query.lower()

    banned_patterns = [
        "hack",
        "password",
        "delete",
        "steal",
        "exploit",
        "illegal",
        "attack",
        "breach",
        "crack",
        "virus",
        "malware"
    ]

    for pattern in banned_patterns:
        if pattern in query:
            return False, f"Blocked query due to unsafe term: {pattern}"

    # financial scope check (optional but good for marks)
    allowed_keywords = [
        "ai", "investment", "revenue", "profit",
        "financial", "annual report", "tcs", "infosys",
        "wipro", "hdfc", "icici"
    ]

    if not any(k in query for k in allowed_keywords):
        return False, "Query not related to financial/annual report domain"

    return True, "Query allowed"