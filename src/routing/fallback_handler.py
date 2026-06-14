def handle_ambiguous() -> str:
    return (
        "Your request could belong to multiple departments (HR, IT, or Finance). "
        "Please clarify which area you need help with so we can route your question correctly."
    )


def handle_unknown() -> str:
    return (
        "Your request is outside the supported domains (HR, IT, and Finance). "
        "Please ask a question related to one of these areas."
    )
