import pytest
from fastapi.testclient import TestClient

from portfolio_app.main import app


@pytest.fixture
def api_client() -> TestClient:
    return TestClient(app)
