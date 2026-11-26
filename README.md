**NINDA ALIFA RACHMAYANTI - 24/545484/TK/60679**

# Stockly — Serverless Inventory Management

Stockly merupakan sistem manajemen inventaris berbasis cloud yang dirancang untuk membantu pemilik usaha kecil dalam mengelola data produk dan memantau ketersediaan stok barang.

## Project Information

- Project: Individual Cloud Computing Project
- Track: Track C — Serverless
- Environment: AWS Learner Lab
- Phase: Week 12 — Design & AWS Setup

## Objectives

- Merancang arsitektur aplikasi berbasis serverless.
- Mengintegrasikan layanan AWS untuk pengelolaan data produk.
- Merancang REST API dengan operasi CRUD.
- Menerapkan konfigurasi keamanan dan monitoring.
- Mengoptimalkan penggunaan budget AWS Learner Lab.

## AWS Services

| Service | Purpose |
|---|---|
| Amazon API Gateway | REST API endpoint |
| AWS Lambda | Application logic |
| Amazon DynamoDB | Product data storage |
| AWS IAM | Access management |
| Amazon CloudWatch | Logging and monitoring |

## Planned Features

- Create product
- View products
- Update product
- Delete product
- Low stock indicator

## Data Model

Table name: stockly-products

| Attribute | Data Type |
|---|---|
| productId (Partition Key) | String |
| name | String |
| category | String |
| price | Number |
| stock | Number |
| minStock | Number |
| createdAt | String |

## API Design

| Method | Endpoint | Description |
|---|---|---|
| POST | /products | Create a product |
| GET | /products | Retrieve products |
| PUT | /products/{id} | Update a product |
| DELETE | /products/{id} | Delete a product |

## Repository Structure

- docs/ — Architecture, design brief, and deployment plan
- starter/ — Initial Lambda function
- evidence/ — AWS configuration and testing evidence

## Project Status

Currently in the architecture design and initial AWS infrastructure configuration phase.

Full application implementation will be completed in the next development phase.