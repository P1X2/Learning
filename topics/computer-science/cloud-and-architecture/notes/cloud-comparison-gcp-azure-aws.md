---
title: Porównanie Chmur — GCP vs Azure vs AWS (Mapa Odpowiedników)
topic: computer-science
tags:
  - cloud
  - gcp
  - azure
  - aws
updated: 2026-12-30
---

# Porównanie Chmur: GCP vs Azure (+ wzmianka o AWS)

Zestawienie ułatwiające szybkie przełożenie pojęć między **GCP** i **Azure** (nasz główny fokus) oraz **AWS** (największy udział rynkowy na świecie, warto kojarzyć nazwy na rozmowach).

---

## 1. Tabela odpowiedników usług

| Kategoria | **GCP (Fokus)** | **Azure (Fokus)** | **AWS (Wzmianka)** |
| :--- | :--- | :--- | :--- |
| **Managed Kubernetes** | GKE | AKS | EKS |
| **Serverless Containers** | Cloud Run | Azure Container Apps | ECS / AWS Fargate |
| **Functions (FaaS)** | Cloud Run functions | Azure Functions | AWS Lambda |
| **Object Storage** | Cloud Storage (GCS) | Azure Blob Storage | Amazon S3 |
| **Signed Upload Links** | Signed URLs | SAS Tokens | Pre-signed URLs |
| **Managed PostgreSQL** | Cloud SQL / AlloyDB | Azure Database for PostgreSQL | Amazon RDS / Aurora |
| **NoSQL (Key-Value/Doc)** | Firestore / Bigtable | Cosmos DB | DynamoDB |
| **Hurtownia Analityczna** | BigQuery | Azure Synapse / Fabric | Redshift / Athena |
| **Queue / PubSub** | Cloud Pub/Sub | Service Bus (kolejki) / Event Hubs (log) | SQS + SNS / Kinesis |
| **Managed Kafka** | Managed Service for Apache Kafka | Event Hubs (Kafka endpoint) | Amazon MSK |
| **Managed Redis** | Memorystore | Azure Cache for Redis | ElastiCache |
| **Sekrety** | Secret Manager | Key Vault | Secrets Manager |
| **Tożsamość aplikacji** | Workload Identity (IAM) | Managed Identity (Entra ID) | IAM Roles (IRSA) |
| **Rejestr obrazów Docker** | Artifact Registry | Azure Container Registry (ACR) | Amazon ECR |

---

## 2. Wspólne zasady niezależne od dostawcy chmury

1. **Private Subnet + NAT:** bazy danych i mikroserwisy trzymamy w sieci prywatnej (bez publicznego IP), a na zewnątrz wystawiamy tylko Load Balancer / API Gateway.
2. **Bez statycznych haseł w kodzie:** zawsze Workload Identity / Managed Identity / IAM Role + Secret Manager / Key Vault.
3. **Duże pliki omijają backend:** Signed URLs / SAS Tokens / Pre-signed URLs bezpośrednio do Object Storage.
