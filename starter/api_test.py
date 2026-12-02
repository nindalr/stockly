import sys
import json
import boto3
import urllib.request
import urllib.error

from botocore.auth import SigV4Auth
from botocore.awsrequest import AWSRequest

REGION = "us-east-1"
FUNCTION = "stockly-test-function"

session = boto3.Session(region_name=REGION)
client = session.client("lambda")

BASE_URL = client.get_function_url_config(
    FunctionName=FUNCTION
)["FunctionUrl"].rstrip("/")


def request(method, path, data=None):
    url = BASE_URL + path

    payload = (
        json.dumps(data).encode("utf-8")
        if data is not None else None
    )

    credentials = session.get_credentials()
    credentials = credentials.get_frozen_credentials()

    aws_request = AWSRequest(
        method=method,
        url=url,
        data=payload,
        headers={"Content-Type": "application/json"}
    )

    SigV4Auth(
        credentials, "lambda", REGION
    ).add_auth(aws_request)

    req = urllib.request.Request(
        url=url,
        data=payload,
        headers=dict(aws_request.headers),
        method=method
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            status = response.status
            body = response.read().decode()

    except urllib.error.HTTPError as error:
        status = error.code
        body = error.read().decode()

    print(f"{method} {path}")
    print(f"HTTP Status: {status}")

    try:
        print(json.dumps(json.loads(body), indent=2))
    except ValueError:
        print(body)


if __name__ == "__main__":
    method = sys.argv[1].upper()
    path = sys.argv[2]

    data = (
        json.loads(sys.argv[3])
        if len(sys.argv) > 3 else None
    )

    request(method, path, data)