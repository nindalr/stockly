# Stockly — Deployment Plan

## 1. Environment

- Platform: AWS Learner Lab
- Architecture: Serverless
- Region: us-east-1 (planned)

## 2. Infrastructure Configuration

### Amazon DynamoDB

- Table name: stockly-products
- Partition key: productId
- Key type: String
- Capacity mode: On-demand

### AWS Lambda

- Function name: stockly-function
- Runtime: Python 3.12
- Architecture: x86_64
- Memory: 128 MB
- Timeout: 10 seconds
- Execution role: Existing permitted IAM role

### Amazon API Gateway

- API name: stockly-api
- API type: REST API
- Integration: AWS Lambda
- Deployment stage: dev

### Amazon CloudWatch

- Lambda execution logs
- Function invocation monitoring
- Error monitoring

## 3. Deployment Steps

1. Start AWS Learner Lab.
2. Create the DynamoDB table.
3. Create the Lambda function.
4. Configure IAM permissions.
5. Configure Lambda environment variables.
6. Create API Gateway.
7. Integrate API Gateway with Lambda.
8. Deploy the API to the dev stage.
9. Perform connectivity and function testing.
10. Capture configuration and testing evidence.

## 4. Security Plan

- Use IAM roles instead of hardcoded credentials.
- Apply least privilege permissions where permitted.
- Use HTTPS for API communication.
- Do not commit AWS credentials to GitHub.

## 5. Cost Management

- Use DynamoDB on-demand capacity.
- Use minimal Lambda memory configuration.
- Avoid unnecessary AWS resources.
- Monitor the remaining Learner Lab budget.
- Remove unused resources when no longer required.

## 6. Verification Plan

- Verify DynamoDB table availability.
- Verify Lambda function execution.
- Verify Lambda connectivity to DynamoDB.
- Verify API Gateway response.
- Verify CloudWatch execution logs.

## 7. Expected Outcome

The initial serverless infrastructure is configured and ready for further application development.