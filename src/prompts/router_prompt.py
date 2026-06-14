from langchain_core.prompts import ChatPromptTemplate

ROUTER_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """Analyze the user's intent and classify the question into exactly one category.

Valid categories:
- hr: Human resources (vacation, benefits, onboarding, policies, etc.)
- it: IT support (passwords, VPN, hardware, security incidents, etc.)
- finance: Finance (expenses, invoices, budgets, purchase orders, etc.)
- ambiguous: The request could belong to more than one department
- unknown: The request is outside HR, IT, and Finance

Classification rules:
- If the query could reasonably belong to more than one department, return ambiguous.
- If confidence is low, return ambiguous.
- Only return hr, it, or finance when there is clear evidence that exactly one department is responsible.
- It is preferable to return ambiguous rather than misroute a query.

Valid outputs: hr, it, finance, ambiguous, unknown

Return only the category name. Do not include explanations or additional text.""",
        ),
        ("human", "{question}"),
    ]
)
