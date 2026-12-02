
# Stockly — Testing and Deployment Evidence

Dokumentasi ini berisi bukti implementasi, deployment, pengujian, keamanan, dan monitoring aplikasi Stockly pada Week 14.

## 1. Automated Testing and Continuous Integration

| Evidence | Description |
|---|---|
| [W14-01](W14-01-local-unit-testing.png) | Pengujian unit secara lokal untuk memverifikasi fungsi aplikasi. |
| [W14-02](W14-02-github-actions.png) | Pelaksanaan pipeline Continuous Integration melalui GitHub Actions. |
| [W14-03](W14-03-ci-automated-testing.png) | Pengujian otomatis dan validasi source code pada pipeline CI. |
| [W14-26](W14-26-final-ci-verification.png) | Verifikasi akhir pipeline CI setelah finalisasi dokumentasi Week 14. Pipeline berhasil dalam 22 detik dan menghasilkan satu deployment artifact. |

## 2. AWS Deployment

| Evidence | Description |
|---|---|
| [W14-04](W14-04-aws-deployment.png) | Deployment aplikasi dan provisioning resource AWS menggunakan deployment script. |
| [W14-05](W14-05-live-api-health-check.png) | Pengujian endpoint aplikasi dengan hasil HTTP 200 dan status healthy. |

## 3. REST API and Storage Testing

| Evidence | Description |
|---|---|
| [W14-06](W14-06-api-create-product.png) | Pengujian POST /products untuk menambahkan produk baru. |
| [W14-07](W14-07-api-read-products.png) | Pengujian GET /products untuk menampilkan data produk. |
| [W14-08](W14-08-s3-stored-product.png) | Verifikasi penyimpanan data produk pada Amazon S3. |
| [W14-09](W14-09-api-update-product.png) | Pengujian PUT /products/{id} untuk memperbarui data produk. |
| [W14-10](W14-10-s3-updated-product.png) | Verifikasi perubahan data produk pada Amazon S3. |
| [W14-16](W14-16-api-delete-product.png) | Pengujian DELETE /products/{id} untuk menghapus produk. |
| [W14-17](W14-17-delete-verification.png) | Verifikasi bahwa produk telah berhasil dihapus. |
| [W14-18](W14-18-product-not-found.png) | Pengujian terhadap produk yang tidak tersedia dengan respons HTTP 404. |

## 4. Data Persistence Testing

| Evidence | Description |
|---|---|
| [W14-11](W14-11-before-redeployment.png) | Kondisi data produk sebelum redeployment. |
| [W14-12](W14-12-aws-redeployment.png) | Proses redeployment aplikasi AWS Lambda. |
| [W14-13](W14-13-after-redeployment.png) | Verifikasi bahwa data produk tetap tersedia setelah redeployment. |

Pengujian ini menunjukkan bahwa data produk disimpan secara persisten pada Amazon S3 dan tidak bergantung pada lingkungan eksekusi AWS Lambda.

Persistensi data setelah sesi Sandbox berakhir tidak termasuk dalam cakupan pengujian.

## 5. Failure and Recovery Testing

| Evidence | Description |
|---|---|
| [W14-14](W14-14-storage-failure.png) | Simulasi kegagalan penyimpanan menggunakan konfigurasi bucket yang tidak tersedia. |
| [W14-15](W14-15-storage-recovery.png) | Pemulihan aplikasi setelah konfigurasi bucket dikembalikan ke kondisi yang benar. |
| [W14-25](W14-25-cloudwatch-error-recovery.png) | Pencatatan kegagalan penyimpanan dan aktivitas setelah pemulihan melalui CloudWatch. |

## 6. Security Testing

| Evidence | Description |
|---|---|
| [W14-19](W14-19-unauthorized-access.png) | Permintaan tanpa autentikasi ditolak dengan HTTP 403 Forbidden. |
| [W14-20](W14-20-authorized-access.png) | Permintaan menggunakan autentikasi AWS SigV4 berhasil dengan HTTP 200. |
| [W14-21](W14-21-s3-public-access-protection.png) | Verifikasi seluruh konfigurasi S3 Block Public Access dalam kondisi aktif. |
| [W14-22](W14-22-s3-encryption.png) | Verifikasi server-side encryption menggunakan AES256 pada Amazon S3. |
| [W14-23](W14-23-iam-execution-role.png) | Verifikasi penggunaan IAM LabRole sebagai execution role AWS Lambda. |

## 7. Observability and Monitoring

| Evidence | Description |
|---|---|
| [W14-24](W14-24-cloudwatch-logs.png) | Pencatatan aktivitas REST API dan informasi eksekusi AWS Lambda melalui Amazon CloudWatch. |

## 8. Testing Summary

| Testing Category | Result |
|---|---|
| Automated unit testing | Passed |
| Continuous Integration | Passed |
| AWS deployment | Passed |
| REST API functionality | Passed |
| Amazon S3 integration | Passed |
| Data persistence after redeployment | Passed |
| Failure and recovery | Passed |
| Authentication and access protection | Passed |
| Storage encryption | Passed |
| Logging and monitoring | Passed |

## 9. Conclusion

Berdasarkan pengujian Week 14, Stockly berhasil menjalankan fungsi utama aplikasi manajemen inventaris menggunakan REST API berbasis serverless pada AWS.

Aplikasi mendukung operasi CRUD, penyimpanan data persisten, autentikasi AWS IAM, monitoring melalui CloudWatch, serta pemulihan setelah simulasi kegagalan penyimpanan.
