def transform_to_record(payload):
    cw = payload["current_weather"]

    return {
        "source": "open-meteo",
        "schema_version": 1,
        "location": {
            "latitude": payload.get("latitude"),
            "longitude": payload.get("longitude"),
        },
        "observed_at": cw["time"],
        "metrics": {
            "temperature": cw["temperature"],
            "windspeed": cw["windspeed"],
        },
        "weather": {
            "code": cw["weathercode"]
        }
    }
