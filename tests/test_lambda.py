
import importlib
import json
import sys
from pathlib import Path

import boto3
import pytest
from moto import mock_aws

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "starter")
)

BUCKET = "stockly-unit-test"

PRODUCT = {
    "name": "Indomie Goreng",
    "category": "Makanan",
    "price": 3500,
    "stock": 45,
    "minStock": 5
}


@pytest.fixture
def app(monkeypatch):
    monkeypatch.setenv("BUCKET_NAME", BUCKET)
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")

    with mock_aws():
        s3 = boto3.client("s3", region_name="us-east-1")
        s3.create_bucket(Bucket=BUCKET)

        import lambda_function
        module = importlib.reload(lambda_function)

        yield module


def request(app, method, path, data=None):
    event = {
        "rawPath": path,
        "requestContext": {
            "http": {"method": method}
        }
    }

    if data is not None:
        event["body"] = json.dumps(data)

    response = app.lambda_handler(event, None)

    return response["statusCode"], json.loads(response["body"])


def create_sample(app):
    status, body = request(
        app, "POST", "/products", PRODUCT
    )

    assert status == 201

    return body["product"]["productId"]


def test_01_health_check(app):
    status, body = request(app, "GET", "/health")

    assert status == 200
    assert body["status"] == "healthy"


def test_02_create_product(app):
    status, body = request(
        app, "POST", "/products", PRODUCT
    )

    assert status == 201
    assert body["product"]["name"] == "Indomie Goreng"
    assert body["product"]["stock"] == 45
    assert "productId" in body["product"]


def test_03_read_products(app):
    product_id = create_sample(app)

    status, body = request(app, "GET", "/products")

    assert status == 200
    assert body["total"] == 1
    assert body["products"][0]["productId"] == product_id


def test_04_update_product(app):
    product_id = create_sample(app)

    status, body = request(
        app, "PUT", f"/products/{product_id}",
        {"stock": 3}
    )

    assert status == 200
    assert body["product"]["stock"] == 3

    status, body = request(app, "GET", "/products")

    assert status == 200
    assert body["products"][0]["stock"] == 3


def test_05_delete_product(app):
    product_id = create_sample(app)

    status, body = request(
        app, "DELETE", f"/products/{product_id}"
    )

    assert status == 200

    status, body = request(app, "GET", "/products")

    assert status == 200
    assert body["total"] == 0


def test_06_invalid_product(app):
    invalid = {**PRODUCT, "stock": -10}

    status, body = request(
        app, "POST", "/products", invalid
    )

    assert status == 400


def test_07_product_not_found(app):
    status, body = request(
        app, "PUT", "/products/PRD-NOTFOUND",
        {"stock": 10}
    )

    assert status == 404


def test_08_invalid_endpoint(app):
    status, body = request(app, "GET", "/invalid")

    assert status == 404


def test_09_invalid_method(app):
    status, body = request(app, "PATCH", "/products")

    assert status == 405


def test_10_storage_failure(app, monkeypatch):
    monkeypatch.setattr(app, "BUCKET", "missing-bucket")

    status, body = request(app, "GET", "/health")

    assert status == 503


def test_11_storage_recovery(app, monkeypatch):
    product_id = create_sample(app)

    monkeypatch.setattr(app, "BUCKET", "missing-bucket")

    status, body = request(app, "GET", "/health")

    assert status == 503

    monkeypatch.setattr(app, "BUCKET", BUCKET)

    status, body = request(app, "GET", "/health")

    assert status == 200

    status, body = request(app, "GET", "/products")

    assert status == 200
    assert body["products"][0]["productId"] == product_id


def test_12_data_persistence(app):
    product_id = create_sample(app)

    app = importlib.reload(app)

    status, body = request(app, "GET", "/products")

    assert status == 200
    assert body["total"] == 1
    assert body["products"][0]["productId"] == product_id
