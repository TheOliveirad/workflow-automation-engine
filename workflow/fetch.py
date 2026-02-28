from typing import Any, Dict
import requests
from .retry import RetryableError


def fetch_current_weather(
    *,
    base_url: str,
    latitude: float,
    longitude: float,
    timeout_s: float,
) -> Dict[str, Any]:

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": "true",
    }

    try:
        resp = requests.get(base_url, params=params, timeout=timeout_s)
    except requests.RequestException as e:
        raise RetryableError(str(e))

    if resp.status_code >= 500:
        raise RetryableError(f"HTTP {resp.status_code}")

    if resp.status_code >= 400:
        raise RuntimeError(resp.text)

    return resp.json()
