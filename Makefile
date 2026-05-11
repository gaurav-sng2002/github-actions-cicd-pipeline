# Makefile
.PHONY: setup test lint docker-build docker-up

setup:
	chmod +x setup.sh && ./setup.sh

test:
	pytest tests/

lint:
	ruff check .

docker-build:
	docker compose -f docker/docker-compose.yml build

docker-up:
	docker compose -f docker/docker-compose.yml up
