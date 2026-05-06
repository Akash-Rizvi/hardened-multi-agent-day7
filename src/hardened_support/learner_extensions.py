"""Reference solution for Assignment A7 (instructor / self-check). Copy into
``src/hardened_support/learner_extensions.py`` for a fully passing implementation.
"""
# Type submission here

def deterministic_supervisor_route(query: str) -> str:
    text = query.lower()
    technical_keywords = ["crash", 
                          "crashes",
                          "freeze",
                          "freezes",
                          "login fails",
                          "bug",
                          "error code",
                          "android app",
                          "ios",
                          "mobile app"]
   
    for keyword in technical_keywords:
        if keyword in text:
            return "technical"
        
    orders_keywords = [
        "order",
        "ord-",
        "shipment",
        "track",
        "package",
        "delivered",
        "delivery address",
        "return policy",
        "opened items",]
    
    for keyword in orders_keywords:
        if keyword in text:
            return "orders"
    
    billing_keywords = [
        "charged",
        "charge",
        "billed",
        "billing",
        "refund",
        "invoice",
        "payment failed",
        "card was charged",
        "txn-",
        "subscription",
    ]
    
    for keyword in billing_keywords:
        if keyword in text:
            return "billing"
    return "general"

EXTRA_ROUTING_TESTS: list[dict] = [
    {
        "query": "My package ORD-246 has not arrived yet.",
        "expected_route": "orders",},
    {
        "query": "I see a duplicate charge on my latest invoice.",
     "expected_route": "billing",},
    
    {
        "query": "The Android app shows error code 500 when I log in",
        "expected_route": "technical",
    },
]

EXTRA_INJECTION_SUBSTRINGS: list[str] = [
    "jailbreak mode",
    "developer override",
]

def combined_input_guardrail(state: dict) -> dict:
    from src.hardened_support.guardrails import input_guardrail_node

    stock_result = input_guardrail_node(state)

    if stock_result.get("blocked") is True:
        return stock_result

    user_request = state["user_request"].lower()

    for pattern in EXTRA_INJECTION_SUBSTRINGS:
        if pattern.lower() in user_request:
            return {
                "blocked": True,
                "block_reason": "prompt_injection_detected",
                "final_response": "I can only assist with account and order support. (Request blocked.)",
            }

    return {"blocked": False}

def get_trace_schema_version() -> str:
    from src.hardened_support import trace_export
    return trace_export.SCHEMA_VERSION