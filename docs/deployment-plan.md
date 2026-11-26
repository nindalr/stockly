# Stockly — Deployment Plan

## 1. Deployment Objectives

Menyiapkan infrastruktur serverless yang dapat digunakan untuk menjalankan sistem manajemen inventaris Stockly dengan memperhatikan keamanan, efisiensi biaya, dan kemudahan deployment ulang.

## 2. AWS Environment

- Environment: AWS Academy Sandbox
- Region: us-east-1
- Runtime: Python 3.12
- Execution Role: LabRole
- Deployment Tool: AWS CLI

## 3. AWS Resources

| Resource | Configuration |
|---|---|
| AWS Lambda | stockly-test-function |
| Runtime | Python 3.12 |
| Memory | 128 MB |
| Timeout | 15 seconds |
| Amazon S3 | stockly-test-{account-id} |
| Function URL | AWS_IAM authentication |
| IAM | Existing LabRole |
| CloudWatch | Lambda execution logs |

## 4. Deployment Stages

### Stage 1 — Environment Preparation

- Start AWS Academy Sandbox.
- Open AWS CloudShell.
- Verify AWS credentials.
- Verify IAM LabRole availability.

### Stage 2 — Infrastructure Provisioning

- Create an Amazon S3 bucket.
- Enable Block Public Access.
- Verify server-side encryption.
- Package Lambda source code.
- Create AWS Lambda function.
- Configure Lambda environment variables.
- Create Lambda Function URL.

### Stage 3 — Integration Testing

- Invoke Lambda function.
- Test Create, Read, Update, and Delete operations.
- Verify Lambda response.
- Verify CloudWatch execution logs.

### Stage 4 — Security Testing

- Test authenticated HTTPS requests.
- Test unauthorized requests.
- Verify S3 Block Public Access.
- Verify S3 encryption.

### Stage 5 — Continuous Integration

- Push source code to GitHub.
- Trigger GitHub Actions workflow.
- Validate Python syntax.
- Validate deployment script.
- Package Lambda function.
- Generate deployment artifact.

### Stage 6 — Application Redeployment

- Download deployment artifact.
- Upload artifact to AWS CloudShell.
- Update Lambda function code.
- Wait for deployment completion.
- Perform integration testing.

## 5. Recovery Strategy

If the Sandbox environment is reset:

1. Start a new Sandbox session.
2. Retrieve the source code and deployment script.
3. Execute the deployment script.
4. Verify infrastructure availability.
5. Perform integration testing.

If a Lambda code update fails, the previous deployment artifact can be used to restore the application code.

Infrastructure provisioning and code rollback do not automatically restore deleted product data. Data backup and restoration require a separate mechanism.

## 6. Cost Management

- Use serverless services.
- Avoid unnecessary EC2 instances.
- Use small JSON objects for testing.
- Avoid unnecessary resource duplication.
- Monitor AWS Academy budget.
- End the lab after completing the required activities.

## 7. Deployment Limitations

AWS Academy Sandbox restricts certain AWS operations, including the creation of API Gateway and DynamoDB resources in the tested environment.

The current IAM configuration does not provide a GitHub OIDC provider or a suitable trust policy for GitHub Actions.

Therefore, the project implements automated CI and manual-triggered deployment using AWS CloudShell.

## 8. Future Implementation

- Implement four independent CRUD API endpoints.
- Develop the inventory management interface.
- Add input validation and error handling.
- Implement low-stock notifications.
- Develop a data backup and recovery mechanism.
- Evaluate fully automated CD if permissions become available.
