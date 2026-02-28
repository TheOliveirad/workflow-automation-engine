# Workflow Automation Engine

A production-style Python automation pipeline demonstrating resilient
API integration, structured logging, retry strategy, rate-limit
compliance, caching, batch processing, and containerized deployment.

This project models a real-world backend automation workflow --- not
just a script --- using clear architectural boundaries and operational
discipline.

------------------------------------------------------------------------

## What This Project Demonstrates

This repository showcases patterns commonly used in:

-   Scheduled data ingestion pipelines
-   API aggregation services
-   Monitoring and sync jobs
-   ETL-style workflows
-   Backend automation services

Although it fetches weather data, the architecture is reusable for any
external API automation system.

------------------------------------------------------------------------

## Architecture Overview

``` mermaid
flowchart TD
    A[CLI Interface] --> B[Geocode Layer]
    B --> C[Open-Meteo API Fetch]
    C --> D[Retry + Backoff]
    D --> E[Validation Layer]
    E --> F[Transformation Layer]
    F --> G[JSONL Storage]
    A --> H[Structured JSON Logger]
```

Execution flow:

CLI\
→ Geocode (Nominatim, rate-limited + cached)\
→ Fetch weather data (Open-Meteo API)\
→ Retry wrapper with exponential backoff\
→ Strict payload validation\
→ Transform to stable internal schema\
→ Append structured JSON output\
→ Emit structured JSON logs

------------------------------------------------------------------------

## Design Decisions

**Why JSONL instead of JSON?**\
JSONL enables append-only writes, making it more suitable for automation
jobs and batch pipelines.

**Why structured JSON logging?**\
Machine-readable logs simplify observability and integration with
monitoring systems.

**Why geocoding cache?**\
Reduces unnecessary external calls and respects rate-limit policies.

**Why explicit validation layer?**\
Protects downstream logic from schema drift and external API
inconsistencies.

**Why synchronous execution?**\
This project prioritizes clarity and deterministic automation patterns
over concurrency complexity.

------------------------------------------------------------------------

## Key Features

-   Modular architecture (clear separation of concerns)
-   Retry logic with exponential backoff
-   Rate-limit compliance (Nominatim 1 request/sec rule)
-   Persistent coordinate caching
-   Batch processing (`--cities file.txt`)
-   Cron-ready CLI design
-   Dockerized execution
-   Makefile-based developer shortcuts
-   Fully keyless public API usage

------------------------------------------------------------------------

## Project Structure

    workflow/
     ├── config.py
     ├── fetch.py
     ├── geocode.py
     ├── logger.py
     ├── retry.py
     ├── storage.py
     ├── transform.py
     ├── validate.py
    cli.py
    tests/
    Dockerfile
    Makefile
    requirements.txt

------------------------------------------------------------------------

## Installation

``` bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

------------------------------------------------------------------------

## Usage

### Single City

``` bash
python cli.py --city Lisbon --output storage.jsonl
```

### Batch Mode

``` bash
echo -e "Lisbon\nBerlin\nMadrid" > cities.txt
python cli.py --cities cities.txt --output storage.jsonl
```

------------------------------------------------------------------------

## Docker Usage

Build:

``` bash
docker build -t workflow-engine .
```

Run:

``` bash
docker run --rm -v $(pwd):/app workflow-engine --city Lisbon --output storage.jsonl
```

------------------------------------------------------------------------

## Makefile Shortcuts

``` bash
make run
make batch
make docker-build
make docker-run
make test
```

------------------------------------------------------------------------

## Example Output Record

``` json
{
  "source": "open-meteo",
  "schema_version": 1,
  "location": {
    "latitude": 38.75,
    "longitude": -9.125
  },
  "observed_at": "2026-02-28T14:30",
  "metrics": {
    "temperature": 15.6,
    "windspeed": 19.1
  },
  "weather": {
    "code": 0
  }
}
```

------------------------------------------------------------------------

## Example Log Entry

``` json
{
  "ts": "2026-02-28T14:44:45Z",
  "level": "INFO",
  "logger": "workflow",
  "msg": "stored",
  "city": "Lisbon"
}
```

------------------------------------------------------------------------

## Exit Codes

  Code   Meaning
  ------ ------------------------
  0      Success
  2      Input or geocode error
  3      Fetch failure
  4      Validation failure
  5      Storage failure

------------------------------------------------------------------------

## Automation Example (Cron)

``` cron
0 * * * * /usr/bin/python3 /path/to/cli.py --city Lisbon --output /path/to/storage.jsonl >> /path/to/cron.log 2>&1
```

------------------------------------------------------------------------

## Operational Philosophy

This project emphasizes:

-   Deterministic execution
-   Explicit failure handling
-   Clean architectural boundaries
-   Minimal but realistic production patterns
-   Reproducible containerized deployment

It intentionally balances simplicity with professional engineering
discipline.

------------------------------------------------------------------------

## Potential Extensions

-   Pluggable API providers
-   Database persistence layer
-   Async execution model
-   Metrics / observability integration
-   CI/CD pipeline

------------------------------------------------------------------------

## License

MIT License
