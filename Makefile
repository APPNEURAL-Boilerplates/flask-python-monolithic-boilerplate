.PHONY: install dev test lint check docker-up docker-build

install:
	pip install -e ".[dev]"

dev:
	flask --app 'app:create_app()' run --host=0.0.0.0 --port=5000 --debug

test:
	pytest

lint:
	ruff check app tests
	mypy app

check:
	ruff check app tests
	mypy app
	pytest

docker-up:
	docker compose up --build

docker-build:
	docker build -t flask-python-monolithic-boilerplate .
