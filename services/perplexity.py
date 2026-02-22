import os
import requests

def search(query: str):
    """
    Query the Perplexity API for a comprehensive answer.
    Requires PERPLEXITY_API_KEY environment variable.
    Falls back to mock response if API key is not available.
    """
    api_key = os.getenv("PERPLEXITY_API_KEY")
    
    if not api_key:
        # Mock response if no API key
        return f"Perplexity summary for: {query}\n\n[Mock response - set PERPLEXITY_API_KEY environment variable for real results]"
    
    try:
        url = "https://api.perplexity.ai/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "pplx-7b-online",
            "messages": [
                {
                    "role": "user",
                    "content": query
                }
            ],
            "max_tokens": 1000
        }
        
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        if "choices" in data and len(data["choices"]) > 0:
            result = data["choices"][0].get("message", {}).get("content", "No response")
            return result
        
        return f"Perplexity summary for: {query}"
    
    except Exception as e:
        return f"Error querying Perplexity: {str(e)}\n\nMake sure PERPLEXITY_API_KEY is set correctly."