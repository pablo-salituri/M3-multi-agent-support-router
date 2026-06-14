from agents import finance_agent, hr_agent, it_agent
from routing.classifier import classify_intent
from routing.fallback_handler import handle_ambiguous, handle_unknown

_AGENT_ROUTES = {
    "hr": hr_agent.invoke,
    "it": it_agent.invoke,
    "finance": finance_agent.invoke,
}


def invoke(question: str) -> str:
    intent = classify_intent(question)

    if intent in _AGENT_ROUTES:
        return _AGENT_ROUTES[intent](question)
    if intent == "ambiguous":
        return handle_ambiguous()
    return handle_unknown()
