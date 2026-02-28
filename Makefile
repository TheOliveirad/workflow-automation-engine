.PHONY: install run batch docker-build docker-run test

install:
	python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

run:
	python cli.py --city Lisbon --output storage.jsonl

batch:
	python cli.py --cities cities.txt --output storage.jsonl

docker-build:
	docker build -t workflow-engine .

docker-run:
	docker run --rm -v $(PWD):/app workflow-engine --city Lisbon --output storage.jsonl

test:
	pytest -q
