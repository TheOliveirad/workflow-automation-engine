from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    base_url: str = "https://api.open-meteo.com/v1/forecast"
    timeout_s: float = 10.0
    retries: int = 4
    backoff_base_s: float = 0.6
    backoff_max_s: float = 8.0


def load_config() -> Config:
    return Config()
