import requests
import random

def get_unmotivational():
    try:
        # Call ZenQuotes random API
        resp = requests.get("https://zenquotes.io/api/random", timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            if isinstance(data, list) and len(data) > 0:
                quote = data[0].get("q", "")
                author = data[0].get("a", "")
                return f"{quote} — {author}"
    except Exception:
        pass

    # Fallback quotes if API fails
    fallback_quotes = [
        "Don’t bother, it won’t work anyway.",
        "Lower your expectations, reduce disappointment.",
        "Why try, when failure is easier?",
        "Dreams are overrated, naps are better."
    ]
    return random.choice(fallback_quotes)
