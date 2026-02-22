import re
from urllib.parse import quote_plus

import requests

def search(query: str):
    """
    Query the Wayback Machine for snapshots of the given URL
    and return a snapshot URL if available. Always returns a useful result.
    """
    normalized = query.strip()
    if normalized and not normalized.startswith(("http://", "https://")):
        normalized = f"https://{normalized}"

    api_url = f"http://archive.org/wayback/available?url={quote_plus(normalized)}"
    try:
        # Step 1: Get snapshot metadata
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        snapshot = data.get("archived_snapshots", {}).get("closest", {})

        if snapshot.get("available"):
            snapshot_url = snapshot.get("url")
            if snapshot_url and snapshot_url.startswith("http://web.archive.org/"):
                snapshot_url = snapshot_url.replace("http://", "https://", 1)
            return snapshot_url

        search_url = f"https://web.archive.org/web/*/{quote_plus(normalized)}"
        return search_url

    except Exception as e:
        fallback = f"https://web.archive.org/web/*/{quote_plus(normalized)}"
        return fallback