class ValidationError(ValueError):
    pass


def validate_openmeteo_payload(payload):
    if "current_weather" not in payload:
        raise ValidationError("Missing 'current_weather'")

    cw = payload["current_weather"]

    required = ["temperature", "windspeed", "weathercode", "time"]

    for key in required:
        if key not in cw:
            raise ValidationError(f"Missing '{key}' in current_weather")

    return payload
