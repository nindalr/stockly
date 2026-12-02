import base64
import json
import logging
import os
import re
import uuid
from datetime import datetime, timezone

import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")
BUCKET = os.environ["BUCKET_NAME"]
PREFIX = "products/"
VERSION = "2.0.0"

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def respond(status, data):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(data)
    }


def product_key(product_id):
    return f"{PREFIX}{product_id}.json"


def parse_body(event):
    body = event.get("body") or "{}"

    if event.get("isBase64Encoded"):
        body = base64.b64decode(body).decode("utf-8")

    data = json.loads(body)

    if not isinstance(data, dict):
        raise ValueError("Request body must be a JSON object")

    return data


def validate_product(data):
    for field in ("name", "category"):
        value = data.get(field)

        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} must be a non-empty string")

    for field in ("price", "stock", "minStock"):
        value = data.get(field)

        if type(value) is not int or value < 0:
            raise ValueError(
                f"{field} must be a non-negative integer"
            )


def save_product(product):
    s3.put_object(
        Bucket=BUCKET,
        Key=product_key(product["productId"]),
        Body=json.dumps(product),
        ContentType="application/json"
    )


def get_product(product_id):
    try:
        result = s3.get_object(
            Bucket=BUCKET,
            Key=product_key(product_id)
        )

        return json.loads(result["Body"].read())

    except ClientError as error:
        code = error.response["Error"]["Code"]

        if code in ("NoSuchKey", "404", "NotFound"):
            return None

        raise


def create_product(event):
    data = parse_body(event)
    validate_product(data)

    product = {
        "productId": f"PRD-{uuid.uuid4().hex.upper()}",
        "name": data["name"].strip(),
        "category": data["category"].strip(),
        "price": data["price"],
        "stock": data["stock"],
        "minStock": data["minStock"],
        "createdAt": datetime.now(timezone.utc).isoformat()
    }

    save_product(product)

    logger.info("CREATE: %s", product["productId"])

    return respond(201, {
        "message": "Product created successfully",
        "product": product
    })


def list_products():
    products = []

    paginator = s3.get_paginator("list_objects_v2")

    for page in paginator.paginate(
        Bucket=BUCKET,
        Prefix=PREFIX
    ):
        for item in page.get("Contents", []):
            if not item["Key"].endswith(".json"):
                continue

            result = s3.get_object(
                Bucket=BUCKET,
                Key=item["Key"]
            )

            products.append(
                json.loads(result["Body"].read())
            )

    logger.info("READ: %s products", len(products))

    return respond(200, {
        "total": len(products),
        "products": products
    })


def update_product(product_id, event):
    product = get_product(product_id)

    if product is None:
        return respond(404, {
            "error": "Product not found"
        })

    data = parse_body(event)

    for field in (
        "name", "category", "price", "stock", "minStock"
    ):
        if field in data:
            product[field] = data[field]

    validate_product(product)

    product["updatedAt"] = (
        datetime.now(timezone.utc).isoformat()
    )

    save_product(product)

    logger.info("UPDATE: %s", product_id)

    return respond(200, {
        "message": "Product updated successfully",
        "product": product
    })


def delete_product(product_id):
    product = get_product(product_id)

    if product is None:
        return respond(404, {
            "error": "Product not found"
        })

    s3.delete_object(
        Bucket=BUCKET,
        Key=product_key(product_id)
    )

    logger.info("DELETE: %s", product_id)

    return respond(200, {
        "message": "Product deleted successfully",
        "productId": product_id
    })


def health_check():
    s3.head_bucket(Bucket=BUCKET)

    return respond(200, {
        "application": "Stockly",
        "version": VERSION,
        "storage": "Amazon S3",
        "status": "healthy"
    })


def lambda_handler(event, context):
    method = (
        event.get("requestContext", {})
        .get("http", {})
        .get("method", "")
        .upper()
    )

    path = event.get("rawPath", "/").rstrip("/") or "/"

    logger.info("REQUEST: %s %s", method, path)

    try:
        if method == "GET" and path == "/health":
            return health_check()

        if path == "/products":
            if method == "POST":
                return create_product(event)

            if method == "GET":
                return list_products()

            return respond(405, {
                "error": "Method not allowed"
            })

        match = re.fullmatch(
            r"/products/([A-Za-z0-9_-]+)", path
        )

        if match:
            product_id = match.group(1)

            if method == "PUT":
                return update_product(product_id, event)

            if method == "DELETE":
                return delete_product(product_id)

            return respond(405, {
                "error": "Method not allowed"
            })

        return respond(404, {
            "error": "Endpoint not found"
        })

    except ValueError as error:
        logger.warning("VALIDATION: %s", error)

        return respond(400, {
            "error": str(error)
        })

    except ClientError:
        logger.exception("AWS storage operation failed")

        return respond(503, {
            "error": "Storage service unavailable"
        })

    except Exception:
        logger.exception("Unexpected application error")

        return respond(500, {
            "error": "Internal server error"
        })
