#!/bin/bash

set -euo pipefail
export AWS_PAGER=""

cd "$(dirname "$0")"

REGION="us-east-1"
FUNCTION="stockly-test-function"

ACCOUNT_ID=$(aws sts get-caller-identity \
  --query Account --output text)

BUCKET="stockly-test-${ACCOUNT_ID}"

ROLE_ARN=$(aws iam get-role \
  --role-name LabRole \
  --query Role.Arn \
  --output text)

echo "=== STOCKLY WEEK 14 DEPLOYMENT ==="

echo "[1/5] Preparing S3 bucket..."

if aws s3api head-bucket \
  --bucket "$BUCKET" 2>/dev/null; then

  echo "Existing bucket found. Preserving product data."

else

  aws s3api create-bucket \
    --bucket "$BUCKET" \
    --region "$REGION"

fi

aws s3api put-public-access-block \
  --bucket "$BUCKET" \
  --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true

aws s3api put-bucket-encryption \
  --bucket "$BUCKET" \
  --server-side-encryption-configuration \
  '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]}'

echo "[2/5] Packaging Lambda code..."

rm -f function.zip
zip -j function.zip lambda_function.py

echo "[3/5] Deploying Lambda function..."

if aws lambda get-function \
  --function-name "$FUNCTION" \
  --region "$REGION" >/dev/null 2>&1; then

  echo "Existing Lambda found. Updating code..."

  aws lambda update-function-code \
    --function-name "$FUNCTION" \
    --zip-file fileb://function.zip \
    --region "$REGION"

  aws lambda wait function-updated-v2 \
    --function-name "$FUNCTION" \
    --region "$REGION"

  aws lambda update-function-configuration \
    --function-name "$FUNCTION" \
    --environment "Variables={BUCKET_NAME=$BUCKET}" \
    --region "$REGION"

  aws lambda wait function-updated-v2 \
    --function-name "$FUNCTION" \
    --region "$REGION"

else

  echo "Creating new Lambda function..."

  aws lambda create-function \
    --function-name "$FUNCTION" \
    --runtime python3.12 \
    --role "$ROLE_ARN" \
    --handler lambda_function.lambda_handler \
    --zip-file fileb://function.zip \
    --timeout 15 \
    --memory-size 128 \
    --environment "Variables={BUCKET_NAME=$BUCKET}" \
    --region "$REGION"

  aws lambda wait function-active-v2 \
    --function-name "$FUNCTION" \
    --region "$REGION"

fi

echo "[4/5] Configuring secure Function URL..."

if aws lambda get-function-url-config \
  --function-name "$FUNCTION" \
  --region "$REGION" >/dev/null 2>&1; then

  aws lambda update-function-url-config \
    --function-name "$FUNCTION" \
    --auth-type AWS_IAM \
    --region "$REGION"

else

  aws lambda create-function-url-config \
    --function-name "$FUNCTION" \
    --auth-type AWS_IAM \
    --region "$REGION"

fi

echo "[5/5] Running health check..."

aws lambda invoke \
  --function-name "$FUNCTION" \
  --cli-binary-format raw-in-base64-out \
  --payload '{"rawPath":"/health","requestContext":{"http":{"method":"GET"}}}' \
  --region "$REGION" \
  response.json

python3 -m json.tool response.json

python3 - <<'PY'
import json

with open("response.json") as file:
    response = json.load(file)

assert response["statusCode"] == 200, "Health check failed"

body = json.loads(response["body"])

assert body["status"] == "healthy", "Application is unhealthy"

print("Health check passed!")
PY

FUNCTION_URL=$(aws lambda get-function-url-config \
  --function-name "$FUNCTION" \
  --region "$REGION" \
  --query FunctionUrl \
  --output text)

echo "===================================="
echo "=== STOCKLY DEPLOYMENT COMPLETED ==="
echo "===================================="
echo "Bucket: $BUCKET"
echo "Function: $FUNCTION"
echo "Endpoint: $FUNCTION_URL"
echo "Authentication: AWS_IAM"
echo "Region: $REGION"
