from agents import finance_agent, hr_agent, it_agent
from observability.langfuse_config import flush_langfuse, get_callback_handler, get_langfuse_client
from routing.classifier import classify_intent
from routing.fallback_handler import handle_ambiguous, handle_unknown

_AGENT_ROUTES = {
    "hr": hr_agent.invoke,
    "it": it_agent.invoke,
    "finance": finance_agent.invoke,
}


def invoke(question: str) -> str:
    langfuse = get_langfuse_client()
    handler = get_callback_handler()
    chain_config = {"callbacks": [handler]}

    # start_as_current_observation() -> Creates span
    with langfuse.start_as_current_observation(
        as_type="span",
        name="support-router",
        input={"question": question},
    ) as root_span:
        with langfuse.start_as_current_observation(
            as_type="span",
            name="intent-classification",
            input={"question": question},
        ) as classification_span:

            """ LangChain generates events and metrics during execution. 
            The Langfuse callback captures these in real time and associates them 
            with the corresponding active span. """
            intent = classify_intent(question, config=chain_config)
            
            # Saves result in Langfuse trace
            classification_span.update(output={"predicted_intent": intent})

        if intent in _AGENT_ROUTES:
            with langfuse.start_as_current_observation(
                as_type="span",
                name=f"{intent}-agent",
                input={"question": question, "domain": intent},
            ) as agent_span:
                response = _AGENT_ROUTES[intent](question, config=chain_config)

                # Saves response in Langfuse trace
                agent_span.update(output={"response": response})

        elif intent == "ambiguous":
            response = handle_ambiguous()
        else:
            response = handle_unknown()

        root_span.update(output={"predicted_intent": intent, "response": response})

    flush_langfuse()

    # Returns query response
    return response
