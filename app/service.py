from app.store import store
from app.utils import generate_code, is_valid_url
from datetime import datetime

def shorten_url(original_url):
    if not is_valid_url(original_url):
        raise ValueError("Invalid URL")

    for code, entry in store.items():
        if entry["url"] == original_url:
            return code

    code = generate_code()
    store[code] = {
        "url": original_url,
        "created_at": datetime.utcnow().isoformat(),
        "hits": 0
    }
    return code

def get_original_url(code):
    if code in store:
        store[code]["hits"] += 1
        return store[code]["url"]
    return None

def get_analytics(code):
    if code not in store:
        return None
    return {
        "url": store[code]["url"],
        "hits": store[code]["hits"],
        "created_at": store[code]["created_at"]
    }
