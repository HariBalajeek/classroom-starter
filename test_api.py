import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from main import app


# Load sample customer data
EXAMPLE = json.loads(
    Path("frontend/example.json").read_text()
)


# Create a reusable testing client
@pytest.fixture(scope="module")
def client():
    with TestClient(app) as client:
        yield client


# 1. Test health endpoint
def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


# 2. Test single prediction
def test_predict(client):
    response = client.post("/predict", json=EXAMPLE)

    assert response.status_code == 200
    assert response.json()["prediction"] in ["Yes", "No"]


# 3. Test batch prediction
def test_batch_predict(client):
    response = client.post(
        "/batch_predict",
        json={"items": [EXAMPLE, EXAMPLE]}
    )

    assert response.status_code == 200
    assert len(response.json()["predictions"]) == 2


# 4. Test invalid input
def test_invalid_input(client):
    data = {**EXAMPLE, "tenure": -1}

    response = client.post("/predict", json=data)

    assert response.status_code == 422