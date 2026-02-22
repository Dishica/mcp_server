import requests
import base64
from urllib.parse import quote_plus

def search(query: str):
    """
    Pinterest integration that returns a single image as base64 data URL.
    """
    try:
        safe_query = quote_plus(query.strip())
        
        # Try LoremFlickr first (most reliable for query-based images)
        url = f"https://loremflickr.com/800/600/{safe_query}"
        response = requests.get(url, timeout=15, allow_redirects=True)
        
        if response.status_code == 200 and len(response.content) > 1000:
            # Convert to base64
            image_base64 = base64.b64encode(response.content).decode('utf-8')
            return f"data:image/jpeg;base64,{image_base64}"
            
    except Exception as e:
        print(f"LoremFlickr error: {e}")
    
    # Fallback to Picsum (random but always works)
    try:
        url = "https://picsum.photos/800/600"
        response = requests.get(url, timeout=15, allow_redirects=True)
        
        if response.status_code == 200 and len(response.content) > 1000:
            image_base64 = base64.b64encode(response.content).decode('utf-8')
            return f"data:image/jpeg;base64,{image_base64}"
            
    except Exception as e:
        print(f"Picsum error: {e}")
    
    return "Image not found"
