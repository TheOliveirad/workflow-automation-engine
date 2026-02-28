from workflow.transform import transform_to_record
from workflow.validate import ValidatedWeather


def test_transform_schema_shape():
    v = ValidatedWeather(
        city="Lisbon",
        country="PT",
        dt=1700000000,
        timezone=0,
        temp=18.5,
        feels_like=18.0,
        humidity=60,
        pressure=1012,
        wind_speed=4.2,
        weather_main="Clear",
        weather_desc="clear sky",
        weather_id=800,
        sunrise=1700000100,
        sunset=1700039000,
    )
    rec = transform_to_record(v, units="metric")
    assert rec["schema_version"] == 1
    assert rec["location"]["city"] == "Lisbon"
    assert rec["metrics"]["units"] == "metric"
    assert rec["observed_at"]["unix"] == 1700000000
    assert rec["observed_at"]["utc"].endswith("Z")