.PHONY: help install test lint format clean docker-run docker-build migrate seed

help:
	@echo "Available commands:"
	@echo "  install     Install dependencies using Poetry"
	@echo "  test        Run tests"
	@echo "  lint        Run linters"
	@echo "  format      Format code"
	@echo "  clean       Clean build artifacts"
	@echo "  docker-build Build Docker image"
	@echo "  docker-run  Run Docker container"
	@echo "  migrate     Run database migrations"
	@echo "  seed        Seed database with test data"

install:
	poetry install

test:
	poetry run pytest tests/ --cov=src --cov-report=html

lint:
	poetry run flake8 src/
	poetry run mypy src/

format:
	poetry run black src/
	poetry run isort src/

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

docker-build:
	docker build -f infra/docker/Dockerfile -t omni-publish-api .

docker-run:
	docker-compose -f infra/docker/docker-compose.yml up

migrate:
	poetry run python scripts/migrate_db.py up

seed:
	poetry run python scripts/seed_content.py

.PHONY: dev
dev:
	poetry run uvicorn src.api.main:app --reload
