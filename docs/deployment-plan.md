
# Stockly — Final Deployment Plan

## 1. Deployment Overview

Stockly merupakan aplikasi manajemen inventaris berbasis REST API yang menggunakan arsitektur serverless pada AWS Academy Sandbox.

Deployment dilakukan menggunakan AWS CloudShell dan AWS CLI melalui script deploy.sh untuk mengotomatisasi provisioning dan pembaruan aplikasi.

## 2. AWS Resources

| Resource | Configuration |
|---|---|
| AWS Region | us-east-1 |
| Lambda Function | stockly-test-function |
| Runtime | Python 3.12 |
| Architecture | x86_64 |
| Memory | 128 MB |
| Timeout | 15 seconds |
| Storage | Amazon S3 |
| Authentication | AWS_IAM |
| Execution Role | LabRole |
| Monitoring | Amazon CloudWatch |
| Application Version | 2.0.0 |

## 3. Deployment Prerequisites

- AWS Academy Sandbox session aktif.
- AWS CloudShell dapat diakses.
- AWS CLI telah tersedia.
- IAM LabRole tersedia.
- Source code tersedia pada GitHub.

## 4. Infrastructure Deployment

Jalankan perintah berikut melalui AWS CloudShell:

```bash
git clone https://github.com/nindalr/stockly.git
cd stockly/starter
chmod +x deploy.sh
./deploy.sh
```

Deployment script melakukan:

1. Provisioning Amazon S3.
2. Konfigurasi keamanan dan encryption bucket.
3. Packaging source code Lambda.
4. Pembuatan atau pembaruan Lambda function.
5. Konfigurasi Lambda Function URL.
6. Application health check.

Deployment dinyatakan berhasil apabila health check menghasilkan status 200 dan status aplikasi healthy.

## 5. Application Endpoints

| Method | Endpoint | Function |
|---|---|---|
| GET | /health | Health check |
| POST | /products | Create product |
| GET | /products | Read products |
| PUT | /products/{id} | Update product |
| DELETE | /products/{id} | Delete product |

Seluruh endpoint menggunakan autentikasi AWS IAM dengan AWS Signature Version 4.

## 6. Continuous Integration

GitHub Actions digunakan untuk menjalankan:

- Python syntax validation.
- Bash script validation.
- Dependency installation.
- Automated unit testing.
- Lambda packaging.
- Deployment artifact generation.

Artifact yang dihasilkan berupa function.zip.

Deployment ke AWS dilakukan melalui CloudShell dengan trigger manual. Fully automated Continuous Deployment tidak diterapkan karena keterbatasan IAM dan OIDC pada AWS Academy Sandbox.

## 7. Application Redeployment

Untuk memperbarui aplikasi pada resource yang sudah tersedia, jalankan:

```bash
git pull origin main
cd starter
./deploy.sh
```

Perintah dijalankan dari root repository.

Deployment script akan menggunakan kembali bucket Amazon S3 yang tersedia dan memperbarui kode Lambda tanpa menghapus data produk.

Pengujian Week 14 menunjukkan bahwa data produk tetap tersedia setelah redeployment.

## 8. Security Configuration

Keamanan aplikasi diterapkan melalui:

- AWS_IAM authentication.
- AWS Signature Version 4.
- IAM LabRole execution permissions.
- S3 Block Public Access.
- SSE-S3 encryption menggunakan AES256.
- Tidak menyimpan AWS credentials secara langsung dalam source code.
- CloudWatch logging.

Pengujian akses tanpa autentikasi menghasilkan HTTP Status 403 Forbidden, sedangkan permintaan yang terautentikasi berhasil mengakses aplikasi.

## 9. Deployment Verification

| Verification | Expected Result |
|---|---|
| Lambda deployment | Active |
| Health check | HTTP 200 |
| Create product | HTTP 201 |
| Read products | HTTP 200 |
| Update product | HTTP 200 |
| Delete product | HTTP 200 |
| Product not found | HTTP 404 |
| Unauthorized request | HTTP 403 |
| Storage failure | HTTP 503 |
| Storage recovery | HTTP 200 |
| Data persistence | Product remains available after redeployment |
| CloudWatch | Application activity and errors recorded |

## 10. Failure and Recovery

Simulasi kegagalan dilakukan dengan mengubah konfigurasi BUCKET_NAME pada Lambda menjadi bucket yang tidak tersedia.

Aplikasi mendeteksi kegagalan penyimpanan dan mencatat kesalahan melalui CloudWatch.

Recovery dilakukan dengan mengembalikan konfigurasi BUCKET_NAME ke bucket Stockly yang benar, menunggu pembaruan konfigurasi selesai, kemudian menjalankan health check kembali.

Pengujian berhasil menunjukkan bahwa aplikasi dapat kembali beroperasi setelah konfigurasi diperbaiki.

## 11. Resource Cleanup

Cleanup dilakukan setelah demonstrasi dan pengumpulan evidence selesai.

Resource yang perlu diperiksa:

- Lambda Function URL.
- Lambda function stockly-test-function.
- Amazon S3 bucket milik Stockly.
- CloudWatch log group /aws/lambda/stockly-test-function.

Simpan seluruh evidence sebelum menghapus resource. Hapus data S3 hanya apabila data tersebut sudah tidak diperlukan.

Jangan menghapus IAM LabRole karena merupakan role bawaan environment AWS Academy.

Setelah cleanup selesai, sesi Sandbox dapat diakhiri.

## 12. Environment Limitations

AWS Academy Sandbox memiliki pembatasan permission terhadap pembuatan API Gateway, DynamoDB, dan IAM role baru.

Stockly menggunakan Lambda Function URL, Amazon S3, dan IAM LabRole sebagai alternatif yang dapat dijalankan pada environment tersebut.

Resource dapat terhapus setelah sesi Sandbox berakhir. Deployment script memungkinkan provisioning ulang, tetapi tidak menjamin pemulihan data yang telah terhapus.

## 13. Final Deployment Status

Week 12: Architecture Design and Initial AWS Setup — Completed.

Week 14: Working AWS Application and Final Implementation — Completed.

Stockly berhasil diimplementasikan menggunakan arsitektur serverless dengan REST API, persistent storage, security configuration, automated testing, observability, serta failure and recovery testing.
