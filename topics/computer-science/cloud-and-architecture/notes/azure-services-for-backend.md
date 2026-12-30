---
title: Microsoft Azure — kluczowe usługi dla Java / Kotlin Backend
topic: computer-science
tags:
  - azure
  - cloud
  - kubernetes
  - cosmos-db
updated: 2026-12-30
---

# Microsoft Azure dla Backendowca

Azure dominuje w dużych bankach, ubezpieczeniach, sektorze enterprise i firmach konsultingowych (częste w ogłoszeniach Java + Spring Boot w Polsce).

---

## 1. Mapa głównych usług Azure

* **Obliczenia (Compute):**
  * **AKS (Azure Kubernetes Service):** zarządzany klaster Kubernetes (często zintegrowany z Azure Container Registry — **ACR**).
  * **Azure Container Apps:** zarządzane środowisko kontenerowe oparte o K8s/KEDA pod spodem (skalowanie do zera na podstawie ruchu HTTP lub długości kolejki Service Bus — odpowiednik GCP Cloud Run!).
  * **Azure App Service / Azure Functions:** PaaS do szybkiego hostowania aplikacji webowych (w tym `.jar`) oraz bezserwerowych funkcji zdarzeniowych.
* **Dane i Storage:**
  * **Azure Database for PostgreSQL (Flexible Server)** / **Azure SQL Database** (zarządzany MS SQL Server).
  * **Azure Cosmos DB:** globalnie rozproszona baza NoSQL multi-model (najczęściej API dokumentowe NoSQL/MongoDB; rozliczana w jednostkach przepustowości **RU/s**, ze ścisłym wyborem klucza partycji — podobnie jak w DynamoDB/Cassandrze).
  * **Azure Blob Storage:** obiektowy storage na pliki i backupy (z użyciem **SAS tokens** — odpowiednik Pre-signed URLs).
  * **Azure Cache for Redis:** zarządzany Redis.
* **Messaging:**
  * **Azure Service Bus** (kolejki/topiki biznesowe, Sessions, DLQ) vs **Azure Event Hubs** (streaming wysokowolumenowy z obsługą protokołu Kafka!).
* **Bezpieczeństwo i CI/CD:**
  * **Microsoft Entra ID (dawniej Azure AD) + Managed Identity:** aplikacja na AKS/App Service pobiera token dostępu do Azure SQL, Key Vault czy Service Busa **bez żadnych haseł w konfiguracji**.
  * **Azure Key Vault:** bezpieczne przechowywanie sekretów i certyfikatów.
  * **Azure DevOps (Pipelines / Repos):** bardzo częste narzędzie CI/CD w projektach korporacyjnych Azure.
