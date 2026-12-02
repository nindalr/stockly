# Stockly — Serverless Inventory Management oleh **Ninda Alifa Rachmayanti — 24/545484/TK/60679**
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
| Boto3 and Botocore | AWS SDK and SigV4 authentication |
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
│   ├── README.md
│   ├── W12-*.png
│   └── W14-*.png
├── starter/
│   ├── api_test.py
│   ├── deploy.sh
│   └── lambda_function.py
├── tests/
│   └── test_lambda.py
├── requirements-dev.txt
├── .gitattributes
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
- AWS permissions required for deployment and API invocation.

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

Dokumentasi deployment secara lengkap tersedia pada:

[Stockly Deployment Plan](docs/deployment-plan.md)

## Local Testing

Jalankan perintah berikut dari root repository.

Install testing dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run automated tests:

```bash
python -m pytest tests/ -v
```

Automated unit testing menggunakan Pytest dan Moto untuk menguji application logic serta simulasi interaksi dengan Amazon S3 tanpa memerlukan deployment AWS secara langsung.

## Live API Testing

Stockly menyediakan script `starter/api_test.py` untuk menguji REST API menggunakan autentikasi AWS Signature Version 4 (SigV4).

Script mengambil Lambda Function URL secara otomatis melalui AWS SDK dan menggunakan credentials dari sesi AWS yang aktif tanpa menyimpan credentials di dalam source code.

### Testing Prerequisites

- Active AWS Academy Sandbox session.
- Stockly Lambda function telah berhasil di-deploy.
- Lambda Function URL menggunakan AWS_IAM authentication.
- Python 3 dan Boto3 tersedia.
- Pengguna memiliki permission untuk membaca konfigurasi Function URL dan melakukan authenticated invocation.

Apabila Boto3 belum tersedia, jalankan:

```bash
python3 -m pip install --user boto3
```

Jalankan pengujian melalui AWS CloudShell dari root repository:

```bash
cd starter
```

### 1. Health Check

```bash
python3 api_test.py GET /health
```

Expected result:

- HTTP Status: 200
- Application status: healthy

### 2. Create Product

```bash
python3 api_test.py POST /products '{"name":"Indomie Goreng","category":"Makanan","price":3500,"stock":45,"minStock":5}'
```

Expected result:

- HTTP Status: 201
- Produk berhasil ditambahkan.
- Product ID dihasilkan.
- Data produk tersimpan pada Amazon S3.

Simpan nilai `productId` dari response untuk pengujian update dan delete.

### 3. Read Products

```bash
python3 api_test.py GET /products
```

Expected result:

- HTTP Status: 200
- Daftar produk berhasil ditampilkan.
- Produk yang sebelumnya ditambahkan tersedia pada response.

### 4. Update Product

```bash
python3 api_test.py PUT /products/PRODUCT_ID '{"name":"Indomie Goreng","category":"Makanan","price":3500,"stock":3,"minStock":5}'
```

Ganti `PRODUCT_ID` dengan nilai `productId` yang diperoleh dari hasil Create Product.

Expected result:

- HTTP Status: 200
- Data produk berhasil diperbarui.
- Stok produk berubah dari 45 menjadi 3.

### 5. Verify Updated Product

```bash
python3 api_test.py GET /products
```

Expected result:

- HTTP Status: 200
- Data produk menampilkan stok terbaru.

### 6. Delete Product

```bash
python3 api_test.py DELETE /products/PRODUCT_ID
```

Expected result:

- HTTP Status: 200
- Produk berhasil dihapus dari Amazon S3.

### 7. Verify Product Deletion

```bash
python3 api_test.py GET /products
```

Expected result:

- HTTP Status: 200
- Produk yang telah dihapus tidak lagi tersedia pada daftar produk.

### 8. Product Not Found

```bash
python3 api_test.py DELETE /products/PRODUCT_ID
```

Gunakan kembali ID produk yang sebelumnya telah dihapus.

Expected result:

- HTTP Status: 404
- Aplikasi memberikan respons bahwa produk tidak ditemukan.

### Authentication Testing

Untuk menguji akses tanpa autentikasi, ambil Function URL menggunakan AWS CLI:

```bash
FUNCTION_URL=$(aws lambda get-function-url-config \
  --function-name stockly-test-function \
  --region us-east-1 \
  --query FunctionUrl \
  --output text)
```

Kirim unsigned HTTP request:

```bash
curl -i "${FUNCTION_URL%/}/health"
```

Expected result:

- HTTP Status: 403 Forbidden

Kemudian lakukan authenticated request:

```bash
python3 api_test.py GET /health
```

Expected result:

- HTTP Status: 200

Pengujian ini menunjukkan bahwa Lambda Function URL hanya dapat diakses melalui permintaan yang memiliki autentikasi dan permission AWS yang sesuai.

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

Deployment ke AWS dilakukan melalui CloudShell dengan trigger manual menggunakan deployment script.

Fully automated Continuous Deployment belum diterapkan karena keterbatasan IAM dan OIDC pada AWS Academy Sandbox.

Workflow dapat diakses melalui:

[Stockly GitHub Actions](https://github.com/nindalr/stockly/actions)

## Security

- AWS_IAM authentication pada Lambda Function URL.
- AWS Signature Version 4 (SigV4) untuk authenticated requests.
- IAM LabRole sebagai Lambda execution role.
- S3 Block Public Access.
- Server-side encryption menggunakan SSE-S3 AES256.
- CloudWatch execution logging.
- Tidak menggunakan hardcoded AWS credentials.
- AWS credentials diperoleh dari sesi AWS yang aktif melalui AWS SDK.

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

[Testing and Deployment Evidence](evidence/README.md)

Evidence mencakup perkembangan Week 12 hingga implementasi final Week 14.

| Evidence Category | Total |
|---|---|
| Week 12 — Initial Architecture and AWS Setup | 11 screenshots |
| Week 14 — Final Implementation and Testing | 26 screenshots |
| Total | 37 screenshots |

Evidence Week 14 mencakup:

- Automated unit testing.
- GitHub Actions Continuous Integration.
- AWS infrastructure deployment.
- Live REST API testing.
- Amazon S3 storage verification.
- Data persistence after redeployment.
- Failure and recovery testing.
- Authentication and security verification.
- CloudWatch logging and monitoring.
- Final CI pipeline verification.

## Cleanup

Setelah demonstrasi dan pengumpulan evidence selesai:

1. Hapus Lambda Function URL dan fungsi Lambda Stockly.
2. Hapus data pengujian dan bucket S3 apabila tidak diperlukan lagi.
3. Hapus CloudWatch log group Stockly apabila evidence telah disimpan.
4. Akhiri sesi AWS Academy Sandbox.

IAM LabRole tidak perlu dihapus karena merupakan role bawaan AWS Academy.

Resource Sandbox dapat terhapus setelah sesi berakhir. Deployment script disediakan untuk membantu provisioning ulang, tetapi tidak menjamin pemulihan data yang telah terhapus.

## Project Status

Week 12 — Architecture Design and Initial AWS Setup: Completed.

Week 14 — Working AWS Application and Final Implementation: Completed.

Stockly telah berhasil diimplementasikan sebagai aplikasi REST API berbasis serverless dengan operasi CRUD, persistent storage, keamanan akses, automated testing, monitoring, serta mekanisme failure and recovery.
