import json
import os
import time
import requests
from .retry import RetryableError

CACHE_PATH = os.path.join(os.path.dirname(__file__), "geocode_cache.json")


def _load_cache():
    if not os.path.exists(CACHE_PATH):
        return {}
    try:
        with open(CACHE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _save_cache(cache):
    with open(CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=2)


def geocode_city(city: str):
    city_key = city.lower().strip()
    cache = _load_cache()

    # 1️⃣ Check cache first
    if city_key in cache:
        return cache[city_key]["lat"], cache[city_key]["lon"]

    # 2️⃣ Respect Nominatim rate limit
    time.sleep(1)

    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": city,
        "format": "json",
        "limit": 1
    }

    headers = {
        "User-Agent": "workflow-automation-engine"
    }

    try:
        resp = requests.get(url, params=params, headers=headers, timeout=10)
    except requests.RequestException as e:
        raise RetryableError(str(e))

    if resp.status_code >= 500:
        raise RetryableError(f"HTTP {resp.status_code}")

    if resp.status_code >= 400:
        raise RuntimeError(resp.text)

    data = resp.json()
    if not data:
        raise RuntimeError("City not found")

    lat = float(data[0]["lat"])
    lon = float(data[0]["lon"])

    # 3️⃣ Store in cache
    cache[city_key] = {
        "lat": lat,
        "lon": lon
    }
    _save_cache(cache)

    return lat, lon
