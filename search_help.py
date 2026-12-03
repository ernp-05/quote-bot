import requests

API_URL = "https://api.vndb.org/kana/vn"

def basic_novel_search(query: str, page: int = 1) -> list[dict]:
    payload = {
        "filters": ["search", "=", query],
        "fields": "title,id,image.url",
        "sort": "searchrank",
        "results": 25,
        "page": page,
    }
    response = requests.post(API_URL, json=payload)
    response.raise_for_status()
    data = response.json()

    results = []
    for item in data.get("results", []):
        image = item.get("image") or {}
        results.append({
            "title": item.get("title"),
            "id": item.get("id"),
            "url": image.get("url"),
        })
    return results
