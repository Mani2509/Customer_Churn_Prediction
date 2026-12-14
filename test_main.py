
from fastapi.testclient import TestClient
from main_fastapi import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200


def test_predict_endpoint_exists():
    response = client.post("/predict", json={})
    assert response.status_code != 404


def test_batch_endpoint_exists():
    response = client.post("/predict/batch", json={})
    assert response.status_code != 404


def test_invalid_prediction_input():
    response = client.post("/predict", json={})
    assert response.status_code in [422, 400]


def test_invalid_batch_input():
    response = client.post("/predict/batch", json={})
    assert response.status_code in [422, 400]
