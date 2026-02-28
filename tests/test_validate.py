import pytest

from workflow.validate import ValidationError, validate_openweather_payload


def sample_payload():
    return {
        "name": "Lisbon",
        "dt": 1700000000,
        "timezone": 0,
        "sys": {"country": "PT", "sunrise": 1700000100, "sunset": 1700039000},
        "main": {"temp": 18.5, "feels_like": 18.0, "humidity": 60, "pressure": 1012},
        "wind": {"speed": 4.2},
        "weather": [{"id": 800, "main": "Clear", "description": "clear sky"}],
    }


def test_validate_ok():
    v = validate_openweather_payload(sample_payload())
    assert v.city == "Lisbon"
    assert v.country == "PT"
    assert v.temp == 18.5
    assert v.weather_id == 800


def test_validate_missing_key():
    p = sample_payload()
    del p["main"]
    with pytest.raises(ValidationError):
        validate_openweather_payload(p)


def test_validate_weather_empty():
    p = sample_payload()
    p["weather"] = []
    with pytest.raises(ValidationError):
        validate_openweather_payload(p)