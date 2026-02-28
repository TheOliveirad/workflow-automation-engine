from __future__ import annotations

import argparse
import logging
from typing import Any, Dict, List

from workflow.config import load_config
from workflow.fetch import fetch_current_weather
from workflow.geocode import geocode_city
from workflow.logger import get_logger
from workflow.retry import RetryableError, retry
from workflow.storage import append_jsonl
from workflow.transform import transform_to_record
from workflow.validate import ValidationError, validate_openmeteo_payload


def parse_args():
    parser = argparse.ArgumentParser(description="Open-Meteo automation workflow")
    parser.add_argument("--city", help="Single city")
    parser.add_argument("--cities", help="Path to file with city names (one per line)")
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-level", default="INFO")
    return parser.parse_args()


def is_retryable(exc: Exception) -> bool:
    return isinstance(exc, RetryableError)


def load_cities(args) -> List[str]:
    if args.city:
        return [args.city]

    if args.cities:
        with open(args.cities, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]

    raise RuntimeError("Provide --city or --cities")


def main() -> int:
    args = parse_args()
    logger = get_logger("workflow")
    logger.setLevel(getattr(logging, args.log_level.upper(), logging.INFO))

    cfg = load_config()

    try:
        cities = load_cities(args)
    except Exception as e:
        logger.error("input_error", extra={"extra_fields": {"error": str(e)}})
        return 2

    for city in cities:
        logger.info("start", extra={"extra_fields": {"city": city}})

        try:
            lat, lon = geocode_city(city)
        except Exception as e:
            logger.error("geocode_failed", extra={"extra_fields": {"city": city, "error": str(e)}})
            continue

        def do_fetch() -> Dict[str, Any]:
            return fetch_current_weather(
                base_url=cfg.base_url,
                latitude=lat,
                longitude=lon,
                timeout_s=cfg.timeout_s,
            )

        try:
            payload = retry(
                do_fetch,
                retries=cfg.retries,
                backoff_base_s=cfg.backoff_base_s,
                backoff_max_s=cfg.backoff_max_s,
                is_retryable=is_retryable,
            )
        except Exception as e:
            logger.error("fetch_failed", extra={"extra_fields": {"city": city, "error": str(e)}})
            continue

        try:
            validated = validate_openmeteo_payload(payload)
            record = transform_to_record(validated)
        except (ValidationError, ValueError) as e:
            logger.error("validation_failed", extra={"extra_fields": {"city": city, "error": str(e)}})
            continue

        try:
            append_jsonl(args.output, record)
            logger.info("stored", extra={"extra_fields": {"city": city}})
        except Exception as e:
            logger.error("storage_failed", extra={"extra_fields": {"city": city, "error": str(e)}})

    logger.info("done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
