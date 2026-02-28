# Workflow Automation Engine

A production-style Python automation pipeline demonstrating resilient
API integration, structured logging, retry strategy, rate-limit
compliance, caching, batch processing, and containerized deployment.

This project models a real-world backend automation workflow --- not
just a script --- using clear architectural boundaries and operational
discipline.

------------------------------------------------------------------------

## CLI Demo

The full terminal demo (batch mode + structured logging + JSONL storage)
can be viewed here:

[![asciicast](https://asciinema.org/a/803872.svg)](https://asciinema.org/a/803872)

This demonstration shows:

-   Batch processing (`--cities`)
-   Structured JSON logging
-   Deterministic append-only JSONL output
-   End-to-end CLI execution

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

CLI → Geocode (Nominatim, rate-limited + cached) →\
Fetch weather data (Open-Meteo API) →\
Retry wrapper with exponential backoff →\
Strict payload validation →\
Transform to stable internal schema →\
Append structured JSON output →\
Emit structured JSON logs

------------------------------------------------------------------------

## Key Engineering Decisions

**JSONL instead of JSON** - Enables append-only writes - Suitable for
automation jobs and batch pipelines

**Structured JSON logging** - Machine-readable - Easily integrated into
monitoring systems

**Geocoding cache** - Prevents unnecessary external calls - Respects
rate-limit policies

**Explicit validation layer** - Protects downstream logic from schema
drift

**Synchronous execution** - Prioritizes determinism and operational
clarity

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

## Docker

Build:

``` bash
docker build -t workflow-engine .
```

Run:

``` bash
docker run --rm -v $(pwd):/app workflow-engine --city Lisbon --output storage.jsonl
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

## Exit Codes

  Code   Meaning
  ------ ------------------------
  0      Success
  2      Input or geocode error
  3      Fetch failure
  4      Validation failure
  5      Storage failure

------------------------------------------------------------------------

## Operational Philosophy

This project emphasizes:

-   Deterministic execution
-   Explicit failure handling
-   Clean architectural boundaries
-   Reproducible containerized deployment

It balances simplicity with realistic production engineering discipline.

------------------------------------------------------------------------

## License

MIT
