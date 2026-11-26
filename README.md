**NINDA ALIFA RACHMAYANTI - 24/545484/TK/60679**


# Stockly — Serverless Inventory Management

Stockly merupakan sistem manajemen inventaris berbasis cloud yang dirancang untuk membantu toko dalam mengelola data produk, harga, dan stok barang menggunakan arsitektur serverless pada AWS.

## Project Information

- Project: Stockly
- Course: Cloud Computing
- Track: C — Serverless
- Environment: AWS Academy Sandbox
- Region: us-east-1

## Project Objectives

- Mengelola data produk melalui operasi CRUD.
- Menyimpan data produk secara terpusat pada AWS.
- Menerapkan arsitektur serverless tanpa pengelolaan server.
- Menerapkan keamanan akses dan monitoring.
- Mengotomatisasi proses build dan provisioning infrastruktur.

## Architecture

![Stockly Architecture](docs/architecture.png)

## Technology Stack

| Technology | Function |
|---|---|
| AWS Lambda | Application logic |
| Lambda Function URL | HTTPS endpoint |
| Amazon S3 | Product JSON storage |
| AWS IAM LabRole | Access management |
| Amazon CloudWatch | Logging and monitoring |
| Python 3.12 | Backend programming language |
| AWS CLI | Infrastructure deployment |
| GitHub Actions | Continuous Integration |
| GitHub | Version control |

## Data Entity

Stockly menggunakan satu entitas utama, yaitu Product.

| Attribute | Data Type | Description |
|---|---|---|
| productId | String | Unique product identifier |
| name | String | Product name |
| category | String | Product category |
| price | Number | Product price |
| stock | Number | Available stock |
| minStock | Number | Minimum stock threshold |
| createdAt | String | Product creation timestamp |

Data produk direncanakan disimpan sebagai JSON objects pada Amazon S3.

## Planned API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /products | Create a product |
| GET | /products | Retrieve products |
| PUT | /products/{id} | Update a product |
| DELETE | /products/{id} | Delete a product |

Endpoint tersebut merupakan rancangan implementasi tahap berikutnya. Starter code Week 12 digunakan untuk menguji konektivitas dan integrasi CRUD antara AWS Lambda dan Amazon S3.

## Security

- AWS_IAM authentication.
- AWS Signature Version 4 (SigV4).
- IAM LabRole execution permissions.
- S3 Block Public Access.
- Server-side encryption (SSE-S3 AES256).
- CloudWatch execution logging.

## Deployment

Deployment infrastruktur dilakukan melalui AWS CloudShell.

```bash
cd starter
chmod +x deploy.sh
./deploy.sh
```

Script digunakan pada environment yang belum memiliki resource Stockly.

## CI/CD Strategy

GitHub Actions menjalankan proses Continuous Integration secara otomatis ketika terdapat perubahan pada repository.

Pipeline mencakup:

1. Python syntax validation.
2. Deployment script validation.
3. Lambda function packaging.
4. Deployment artifact generation.

Artifact yang dihasilkan digunakan untuk deployment ke AWS Lambda melalui CloudShell dengan trigger manual.

Fully automated CD belum diterapkan karena keterbatasan konfigurasi IAM dan OIDC pada AWS Academy Sandbox.

## Testing Results

| Testing | Status |
|---|---|
| AWS Lambda provisioning | Passed |
| Amazon S3 provisioning | Passed |
| Lambda-S3 CRUD integration | Passed |
| Unauthorized access testing | Passed |
| S3 security configuration | Passed |
| CloudWatch logging | Passed |
| Automated infrastructure deployment | Passed |
| GitHub Actions CI | Passed |
| Artifact-based deployment | Passed |

## Environment Limitations

Rancangan awal menggunakan API Gateway dan DynamoDB. Namun, pembuatan resource tersebut mengalami pembatasan permission pada AWS Academy Sandbox.

Sebagai alternatif, Stockly menggunakan Lambda Function URL dan Amazon S3 dengan tetap mempertahankan pendekatan serverless.

Resource Sandbox dapat terhapus setelah sesi berakhir. Deployment script disediakan untuk membantu proses provisioning ulang.

## Project Status

Week 12 — Architecture Design and Initial AWS Setup.

Implementasi endpoint CRUD secara terpisah dan pengembangan antarmuka pengguna direncanakan pada tahap berikutnya.