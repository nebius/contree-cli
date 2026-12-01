.PHONY: lint check tests docs docs-clean

all: check tests

lint:
	uv run ruff format
	uv run ruff check --fix

check: lint

tests: check
	uv run pytest

docs-mintlify:
	$(MAKE) -C docs mintlify

docs:
	$(MAKE) -C docs html

docs-clean:
	$(MAKE) -C docs clean
