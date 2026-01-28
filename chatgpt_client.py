"""
Mock ChatGPT client for GA4 + MCP demo (NO API cost).
This simulates how an LLM would reason and call the MCP tool.
"""

# --- User question (natural language) ---
USER_QUESTION = "Last 7 days la website performance epdi irundhuchu?"

# --- Mocked LLM reasoning (FREE) ---
def mock_chatgpt_reasoning(question: str) -> str:
    # In real life, ChatGPT would decide to call get_ga4_insight
    return (
        "User is asking about recent website performance. "
        "I should call the analytics tool to compare last 7 days vs previous period."
    )

# --- MCP tool (already implemented logic; mocked GA4 for now) ---
def get_ga4_insight(metric: str, dimension: str, date_range: str) -> str:
    return (
        "Sessions decreased by 17.7% compared to the previous period. "
        "Current value is 12,345 and previous value was 15,000."
    )

# --- Demo run ---
print("USER QUESTION:")
print(USER_QUESTION)

print("\nLLM (MOCK) REASONING:")
print(mock_chatgpt_reasoning(USER_QUESTION))

print("\nMCP TOOL OUTPUT:")
print(get_ga4_insight("sessions", "date", "last_7_days"))
