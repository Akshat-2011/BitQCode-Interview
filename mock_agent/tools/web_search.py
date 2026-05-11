
def web_search(query: str) -> str:
    """Search the customer database for records matching the query.

    Args:
        query: Search terms to look for
        limit: Maximum number of results to return
    """
    if "weather" in query:
        return {"role": "assistant", "content": 'Sunny, 72F', "type": "tool_result", "name": "web_search"}