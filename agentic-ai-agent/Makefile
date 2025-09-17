.PHONY: install run test lint clean docker-up docker-down

install:
	pip install -r requirements.txt

run:
	python -m api.rest

cli:
	python -m ui.cli

test:
	python -m pytest tests/ -v

lint:
	flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
	black . --check

format:
	black .

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-build:
	docker-compose build

setup-db:
	docker-compose exec postgres psql -U agent_user -d agentic_ai -f /docker-entrypoint-initdb.d/schema.sql

dev: docker-up
	sleep 5
	make setup-db
	make run

generate:
	python -m ui.cli generate "$(PROMPT)"

assemble:
	python -m ui.cli assemble "$(NAME)" --idea-index $(IDEA) --output-index $(OUTPUT)