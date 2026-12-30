---
title: Rozwiązania chmurowe dla backendowca — mapa AWS vs GCP
topic: computer-science
tags:
  - cloud
  - aws
  - gcp
updated: 2026-12-30
---

# Rozwiązania chmurowe: Mapa AWS vs GCP

---

## 1. Porównanie kluczowych usług backendowych

| Kategoria | AWS | Google Cloud (GCP) | Po co na backendzie |
| :--- | :--- | :--- | :--- |
| **Kontenery (Serverless)** | **ECS / AWS Fargate** | **Cloud Run** | Uruchamiasz kontener bez zarządzania klastrem K8s (Cloud Run skaluje do 0) |
| **Managed Kubernetes** | **EKS** | **GKE** | Orkiestracja dużych systemów mikroserwisowych |
| **FaaS (Serverless)** | **AWS Lambda** | **Cloud Run functions** | Reakcja na zdarzenia; uwaga na *Cold Start* JVM (SnapStart / GraalVM) |
| **Object Storage** | **Amazon S3** | **Cloud Storage (GCS)** | Pliki PDF/obrazy/backupy; pobieranie/wgrywanie przez **Pre-signed URLs** |
| **Relacyjny SQL** | **Amazon RDS / Aurora** | **Cloud SQL / AlloyDB** | Zarządzany PostgreSQL/MySQL |
| **NoSQL** | **DynamoDB** | **Firestore / Bigtable** | DynamoDB (key-value serverless); Bigtable (szerokokolumnowa pod wielkie strumienie) |
| **Hurtownia OLAP** | **Redshift / Athena** | **BigQuery** | Analityka kolumnowa na terabajtach zdarzeń |
| **Kolejki / PubSub** | **SQS** + **SNS** | **Cloud Pub/Sub** | Zarządzany messaging bez utrzymania klastra Kafki |
| **Managed Kafka** | **Amazon MSK** | **Managed Kafka** | Pełny protokół Kafki z logiem i replayem |
| **Sekrety** | **Secrets Manager** | **Secret Manager** | Bezpieczne przechowywanie haseł i kluczy API |

---

## 2. Kluczowe koncepcje chmurowe na rozmowach

* **IAM (Least Privilege) & Workload Identity:** zamiast statycznych kluczy API w zmiennych środowiskowych, pod/serwis w EKS/GKE dostaje przypisaną rolę IAM z krótkotrwałymi tokenami.
* **VPC (Public vs Private Subnet + NAT Gateway):** Load Balancer stoi w *Public Subnet*, a backend i baza danych siedzą bezpiecznie w *Private Subnet* (bez publicznego IP). Ruch wychodzący z mikroserwisów do internetu (np. API Stripe) przechodzi przez **NAT Gateway**.
* **Pre-signed URL:** dla dużych plików użytkowników backend autoryzuje request i wystawia podpisany tymczasowy link do S3/GCS — przeglądarka wysyła plik bezpośrednio do chmury bez obciążania wątków Spring Boota.
* **IaC (Terraform):** definiowanie zasobów chmurowych jako kodu wersjonowanego w Gicie.
