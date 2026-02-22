from services import wayback, perplexity, omnisearch, pinterest

def run_query(service: str, query: str):
    """
    Dispatches the query to the correct service module.
    Each service must have a `search(query: str)` function.
    """
    if service == "wayback":
        result = wayback.search(query)
    elif service == "perplexity":
        result = perplexity.search(query)
    elif service == "omnisearch":
        result = omnisearch.search(query)
    elif service == "pinterest":
        result = pinterest.search(query)
    else:
        result = {"error": f"Service '{service}' not supported"}
    return result