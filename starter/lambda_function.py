import json
import os
import boto3
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

dynamodb = boto3.client("dynamodb")

TABLE_NAME = os.environ.get(
    "TABLE_NAME", "stockly-products"
)


def lambda_handler(event, context):
    try:
        response = dynamodb.describe_table(
            TableName=TABLE_NAME
        )

        table_status = response["Table"]["TableStatus"]

        logger.info("DynamoDB connection successful")

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "application": "Stockly",
                "status": "success",
                "message": "AWS connectivity test successful",
                "database": TABLE_NAME,
                "tableStatus": table_status
            })
        }

    except Exception:
        logger.exception("Connectivity test failed")

        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "application": "Stockly",
                "status": "error",
                "message": "AWS connectivity test failed"
            })
        }