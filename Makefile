test-unit:
	cd backend && uv run pytest tests/unit -q

test-integration:
	cd backend && uv run pytest tests/integration -q

test-all:
	cd backend && uv run pytest -q