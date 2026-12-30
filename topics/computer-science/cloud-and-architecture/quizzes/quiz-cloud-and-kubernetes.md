---
title: Quiz interaktywny — Chmura (GCP, Azure, AWS), Terraform, CI/CD i Kubernetes
topic: computer-science
tags:
  - quiz
  - cloud
  - gcp
  - azure
  - terraform
  - kubernetes
updated: 2026-12-30
---

# Quiz: Chmura (GCP / Azure / AWS), Terraform, CI/CD i Kubernetes

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj quiz HTML (radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte po jednym i oceniaj wg kryteriów.

---

## Bank pytań (8 pytań)

1. **[GCP vs Azure]** Podaj odpowiedniki w **GCP** i **Azure** dla: zarządzanego Kubernetesa, bezserwerowych kontenerów skalowanych do zera, zarządzanego PostgreSQL oraz magazynu sekretów.
   * *Kryteria:* GKE ↔ AKS; Cloud Run ↔ Azure Container Apps; Cloud SQL ↔ Azure Database for PostgreSQL; Secret Manager ↔ Key Vault.
2. **[Pre-signed / Signed URL / SAS]** Jak bezpiecznie obsłużyć wgrywanie 100 MB plików PDF od użytkowników w GCP lub Azure, nie obciążając aplikacji Spring Boot?
   * *Kryteria:* backend wystawia krótkotrwały podpisany link (**Signed URL** w GCS / **SAS Token** w Azure Blob / **Pre-signed URL** w S3) i klient wysyła plik bezpośrednio do Object Storage.
3. **[Tożsamość w Chmurze]** Jak aplikacja na GKE lub AKS powinna uwierzytelniać się do Secret Managera / Key Vaulta bez wrzucania haseł i kluczy JSON do zmiennych środowiskowych?
   * *Kryteria:* **Workload Identity** (GCP) / **Managed Identity** (Azure Entra ID) / **IAM Role** (AWS).
4. **[Terraform State]** Do czego służy plik `terraform.tfstate`, dlaczego trzyma się go w zdalnym buckecie (GCS/Azure Blob) z *State Lockingiem*, i czym jest *drift*?
   * *Kryteria:* mapowanie kodu HCL na zasoby w chmurze; remote state + lock chronią przed równoczesnymi zmianami w zespole i wyciekiem sekretów do Gita; *drift* = rozjazd między stanem w konsoli zmienionym ręcznie a kodem Terraforma.
5. **[CI/CD i Migracje DB]** Podczas wdrożenia **Rolling Update** w Kubernetesie przez chwilę działają jednocześnie stara i nowa wersja aplikacji na tej samej bazie SQL. Jak bezpiecznie zmienić nazwę kolumny w Flyway?
   * *Kryteria:* migracja wstecznie kompatybilna (**Expand-and-Contract**): najpierw dodaj nową kolumnę, wdróż kod zapisujący/czytający nową, dopiero w kolejnym deployu usuń starą.
6. **[K8s Probes]** Czym różni się **Liveness Probe** od **Readiness Probe** i dlaczego w Liveness nie wolno sprawdzać połączenia z bazą danych?
   * *Kryteria:* Readiness wypina pod z `Service`, Liveness restartuje kontener; chwilowy problem bazy w Liveness wywoła kaskadowy restart wszystkich podów.
7. **[Graceful Shutdown & OOMKilled]** Jak zapobiec błędom `502` przy wyłączaniu poda na K8s oraz błędom `OOMKilled` w kontenerze JVM?
   * *Kryteria:* `SIGTERM` + `server.shutdown=graceful` + odpowiedni `terminationGracePeriodSeconds`; na OOMKilled: zostawić zapas poza Heapem (`-XX:MaxRAMPercentage=75.0`).
8. **[Obserwowalność]** Dlaczego średnia latencja bywa myląca na produkcji i co w niej sprawdzamy zamiast niej?
   * *Kryteria:* średnia ukrywa długi ogon opóźnień — mierzymy **`p95` i `p99`** oraz używamy **Distributed Tracing** (`traceId` / OpenTelemetry).
