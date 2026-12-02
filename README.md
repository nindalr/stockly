
# Stockly — Serverless Inventory Management

**Ninda Alifa Rachmayanti — 24/545484/TK/60679**

## Project Overview

Stockly merupakan aplikasi manajemen inventaris berbasis cloud yang digunakan untuk mengelola data produk, harga, dan stok barang melalui REST API. Aplikasi menggunakan arsitektur serverless pada AWS sehingga tidak memerlukan pengelolaan server secara langsung.

## Project Information

- Course: Cloud Computing
- Track: C — Serverless
- Environment: AWS Academy Sandbox
- Region: us-east-1
- Application Version: 2.0.0
- Status: Final Implementation — Week 14

## Main Features

- Menambahkan data produk.
- Menampilkan daftar produk.
- Memperbarui informasi dan stok produk.
- Menghapus data produk.
- Menyimpan data secara persisten pada Amazon S3.
- Memeriksa kondisi aplikasi melalui health check.
- Mengamankan akses API menggunakan AWS IAM.
- Mencatat aktivitas dan kesalahan melalui CloudWatch.

## Architecture

![Stockly Architecture](docs/architecture.png)

Stockly menggunakan Lambda Function URL sebagai endpoint HTTPS. Permintaan yang telah terautentikasi diproses oleh AWS Lambda, kemudian data produk disimpan atau diambil dari Amazon S3. Aktivitas aplikasi dicatat melalui Amazon CloudWatch.

## Technology Stack

| Technology | Function |
|---|---|
| AWS Lambda | Application logic |
| Lambda Function URL | REST API HTTPS endpoint |
| Amazon S3 | Persistent JSON storage |
| AWS IAM LabRole | Execution permissions |
| Amazon CloudWatch | Logging and monitoring |
| Python 3.12 | Backend programming language |
| AWS CLI | Infrastructure deployment |
| GitHub Actions | Continuous Integration |
| Pytest and Moto | Automated unit testing |
| GitHub | Version control |

## Data Entity

Stockly menggunakan satu entitas utama, yaitu Product.

| Attribute | Data Type | Description |
|---|---|---|
| productId | String | Unique product identifier |
| name | String | Product name |
| category | String | Product category |
| price | Number | Product price |
| stock | Integer | Available stock |
| minStock | Integer | Minimum stock threshold |
| createdAt | String | Product creation timestamp |
| updatedAt | String | Product update timestamp |

Data produk disimpan sebagai JSON objects pada Amazon S3 dengan prefix `products/`.

## REST API Endpoints

| Method | Endpoint | Description | Success Status |
|---|---|---|---|
| GET | /health | Application health check | 200 |
| POST | /products | Create a product | 201 |
| GET | /products | Retrieve all products | 200 |
| PUT | /products/{id} | Update a product | 200 |
| DELETE | /products/{id} | Delete a product | 200 |

### Example Product Request

```json
{
  "name": "Indomie Goreng",
  "category": "Makanan",
  "price": 3500,
  "stock": 45,
  "minStock": 5
}
```

### Error Handling

| HTTP Status | Description |
|---|---|
| 400 | Invalid request or input |
| 403 | Unauthorized access |
| 404 | Product or endpoint not found |
| 503 | Storage service unavailable |

## Repository Structure

```text
stockly/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── docs/
│   ├── architecture.png
│   └── deployment-plan.md
├── evidence/
├── starter/
│   ├── deploy.sh
│   └── lambda_function.py
├── tests/
│   └── test_lambda.py
├── requirements-dev.txt
├── .gitignore
└── README.md
```

## Deployment

### Prerequisites

- Active AWS Academy Sandbox session.
- AWS CloudShell.
- Existing IAM LabRole.
- AWS CLI and Python 3.
- Git repository access.

### Deployment Steps

Clone the repository through AWS CloudShell:

```bash
git clone https://github.com/nindalr/stockly.git
cd stockly/starter
chmod +x deploy.sh
./deploy.sh
```

Deployment script menjalankan proses berikut:

1. Membuat atau menggunakan kembali bucket Amazon S3.
2. Mengaktifkan Block Public Access dan encryption.
3. Melakukan packaging kode Lambda.
4. Membuat atau memperbarui AWS Lambda.
5. Mengonfigurasi Function URL dengan AWS_IAM.
6. Menjalankan application health check.

Apabila resource sudah tersedia, deployment script akan memperbarui fungsi Lambda tanpa menghapus data produk pada Amazon S3.

## Local Testing

Install testing dependencies:

```bash
pip install -r requirements-dev.txt
```

Run automated tests:

```bash
python -m pytest tests/ -v
```

## CI/CD Strategy

GitHub Actions menjalankan Continuous Integration secara otomatis ketika terdapat perubahan pada repository sesuai konfigurasi workflow.

Pipeline mencakup:

1. Repository checkout.
2. Python environment setup.
3. Dependency installation.
4. Python syntax validation.
5. Deployment script validation.
6. Automated unit testing.
7. Lambda function packaging.
8. Deployment artifact generation.

Deployment ke AWS dilakukan melalui CloudShell dengan trigger manual. Fully automated Continuous Deployment belum diterapkan karena keterbatasan IAM dan OIDC pada AWS Academy Sandbox.

## Security

- AWS_IAM authentication pada Lambda Function URL.
- AWS Signature Version 4 (SigV4) untuk authenticated requests.
- IAM LabRole sebagai Lambda execution role.
- S3 Block Public Access.
- Server-side encryption menggunakan SSE-S3 AES256.
- CloudWatch execution logging.
- Tidak menggunakan hardcoded AWS credentials.

## Testing Results

| Testing Scenario | Result |
|---|---|
| Automated unit testing | Passed |
| GitHub Actions CI | Passed |
| AWS infrastructure deployment | Passed |
| Live API health check | Passed |
| Create product | Passed |
| Read products | Passed |
| Update product | Passed |
| Delete product | Passed |
| S3 data storage verification | Passed |
| Data persistence after redeployment | Passed |
| Product not found handling | Passed |
| Storage failure simulation | Passed |
| Application recovery | Passed |
| Unauthorized access rejection | Passed |
| Authenticated API access | Passed |
| S3 public access protection | Passed |
| S3 encryption verification | Passed |
| IAM execution role verification | Passed |
| CloudWatch logging | Passed |

## Data Persistence

Pengujian dilakukan dengan menyimpan data produk pada Amazon S3, melakukan redeployment AWS Lambda, kemudian mengakses kembali data melalui REST API.

Hasil pengujian menunjukkan bahwa data produk tetap tersedia setelah redeployment karena penyimpanan data terpisah dari application logic.

Persistensi ini berlaku selama resource Amazon S3 masih tersedia, bukan setelah penghapusan resource Sandbox.

## Failure and Recovery

Pengujian kegagalan dilakukan dengan mengubah konfigurasi bucket pada AWS Lambda menjadi bucket yang tidak tersedia.

Aplikasi berhasil mendeteksi kegagalan penyimpanan dan memberikan HTTP Status 503 dengan pesan "Storage service unavailable".

Setelah konfigurasi bucket dikembalikan, health check menghasilkan HTTP Status 200 dan data produk dapat diakses kembali.

Kesalahan tersebut juga berhasil tercatat pada Amazon CloudWatch.

## Architecture Trade-offs

Rancangan awal menggunakan Amazon API Gateway dan DynamoDB. Namun, pembuatan resource tersebut mengalami pembatasan permission pada AWS Academy Sandbox.

Sebagai alternatif, Stockly menggunakan Lambda Function URL dan Amazon S3.

Pendekatan ini tetap mendukung REST API, persistent storage, keamanan akses, dan arsitektur serverless dengan kompleksitas deployment yang lebih rendah.

Amazon S3 sesuai untuk penyimpanan JSON sederhana, tetapi memiliki keterbatasan dibandingkan database khusus dalam melakukan query kompleks dan concurrent updates.

## Evidence

Dokumentasi pengujian tersedia pada folder berikut:

[Testing and Deployment Evidence](evidence/)

Evidence mencakup perkembangan Week 12 hingga implementasi final Week 14.

## Cleanup

Setelah demonstrasi dan pengumpulan evidence selesai:

1. Hapus Lambda Function URL dan fungsi Lambda Stockly.
2. Hapus data pengujian dan bucket S3 apabila tidak diperlukan lagi.
3. Hapus CloudWatch log group Stockly apabila evidence telah disimpan.
4. Akhiri sesi AWS Academy Sandbox.

Resource Sandbox dapat terhapus setelah sesi berakhir. Deployment script disediakan untuk membantu provisioning ulang.

## Project Status

Week 12 — Architecture Design and Initial AWS Setup: Completed.

Week 14 — Working AWS Application and Final Implementation: Completed.

Stockly telah berhasil diimplementasikan sebagai aplikasi REST API berbasis serverless dengan operasi CRUD, persistent storage, keamanan akses, automated testing, monitoring, serta mekanisme failure and recovery.