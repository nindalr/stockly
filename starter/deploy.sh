#!/bin/bash

set -euo pipefail
export AWS_PAGER=""

REGION="us-east-1"
FUNCTION="stockly-test-function"

ACCOUNT_ID=$(aws sts get-caller-identity \
  --query Account --output text)

BUCKET="stockly-test-${ACCOUNT_ID}"

ROLE_ARN=$(aws iam get-role \
  --role-name LabRole \
  --query Role.Arn \
  --output text)

echo "=== STOCKLY DEPLOYMENT ==="

echo "[1/5] Creating S3 bucket..."

aws s3api create-bucket \
  --bucket "$BUCKET" \
  --region "$REGION"

aws s3api put-public-access-block \
  --bucket "$BUCKET" \
  --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true

echo "[2/5] Packaging Lambda code..."

zip -j function.zip lambda_function.py

echo "[3/5] Creating Lambda function..."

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

echo "[4/5] Creating secure Function URL..."

aws lambda create-function-url-config \
  --function-name "$FUNCTION" \
  --auth-type AWS_IAM \
  --region "$REGION"

echo "[5/5] Testing Lambda..."

aws lambda invoke \
  --function-name "$FUNCTION" \
  --cli-binary-format raw-in-base64-out \
  --payload '{}' \
  --region "$REGION" \
  response.json

cat response.json
echo

python3 -c 'import json; assert json.load(open("response.json"))["statusCode"] == 200, "CRUD test failed"'

echo "=== DEPLOYMENT COMPLETED ==="
echo "Bucket: $BUCKET"
echo "Function: $FUNCTION"
