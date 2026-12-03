import requests

VN_API_URL = "https://api.vndb.org/kana/vn"
CHARACTER_API_URL = "https://api.vndb.org/kana/character"


def basic_novel_search(query: str, page: int = 1) -> list[dict]:
    payload = {
        "filters": ["search", "=", query],
        "fields": "title,id,image.url,image.sexual,image.violence",
        "sort": "searchrank",
        "results": 25,
        "page": page,
    }
    response = requests.post(VN_API_URL, json=payload)
    response.raise_for_status()
    data = response.json()

    results = []
    for item in data.get("results", []):
        image = item.get("image") or {}
        results.append({
            "title": item.get("title"),
            "id": item.get("id"),
            "url": image.get("url"),
            "sexual": image.get("sexual"),
            "violence": image.get("violence"),
        })
    return results


def basic_character_search(query: str, page: int = 1) -> list[dict]:
    payload = {
        "filters": ["search", "=", query],
        "fields": "name,id,vns{id,title},image.url,image.sexual,image.violence",
        "sort": "searchrank",
        "results": 25,
        "page": page,
    }
    response = requests.post(CHARACTER_API_URL, json=payload)
    response.raise_for_status()
    data = response.json()

    results = []
    for item in data.get("results", []):
        image = item.get("image") or {}
        vns = []
        seen = set()
        for vn in item.get("vns") or []:
            if vn.get("id") not in seen:
                seen.add(vn.get("id"))
                vns.append({"id": vn.get("id"), "title": vn.get("title")})
        results.append({
            "name": item.get("name"),
            "id": item.get("id"),
            "url": image.get("url"),
            "sexual": image.get("sexual"),
            "violence": image.get("violence"),
            "vns": vns,
        })
    return results
