import pytest
from fastapi.testclient import TestClient

from support_agent.main import app


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)