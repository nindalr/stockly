import json
import boto3
import os
import uuid

s3 = boto3.client("s3")
BUCKET = os.environ["BUCKET_NAME"]

def lambda_handler(event, context):
    key = f"tests/{uuid.uuid4()}.json"

    try:
        product = {
            "productId": "PRD-TEST",
            "name": "Indomie Goreng",
            "price": 3500,
            "stock": 45
        }

        s3.put_object(
            Bucket=BUCKET,
            Key=key,
            Body=json.dumps(product),
            ContentType="application/json"
        )
        print("CREATE: Success")

        response = s3.get_object(Bucket=BUCKET, Key=key)
        data = json.loads(response["Body"].read())
        print("READ:", data)

        data["stock"] = 3

        s3.put_object(
            Bucket=BUCKET,
            Key=key,
            Body=json.dumps(data),
            ContentType="application/json"
        )

        response = s3.get_object(Bucket=BUCKET, Key=key)
        updated = json.loads(response["Body"].read())

        assert updated["stock"] == 3
        print("UPDATE:", updated)

        s3.delete_object(Bucket=BUCKET, Key=key)
        print("DELETE: Success")

        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "application": "Stockly",
                "storage": "Amazon S3",
                "message": "All CRUD tests passed!"
            })
        }

    except Exception as e:
        print("ERROR:", str(e))
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
