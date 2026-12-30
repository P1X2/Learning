---
title: Terraform (Infrastructure as Code) — podstawy dla backendowca
topic: computer-science
tags:
  - terraform
  - iac
  - gcp
  - azure
updated: 2026-12-30
---

# Terraform (IaC) — Podstawy

**Infrastructure as Code (IaC)** polega na definiowaniu całej infrastruktury (baza Postgres, klaster GKE/AKS, tematy Pub/Sub, bucket GCS, uprawnienia IAM) w plikach konfiguracyjnych trzymanych w Gicie zamiast ręcznego wyklikiwania w konsoli chmurowej (*ClickOps*). **Terraform** (oraz jego open-source'owy fork **OpenTofu**) to rynkowy standard multi-cloud.

---

## 1. Podstawowe bloki języka HCL

```hcl
provider "google" {
  project = var.project_id
  region  = "europe-central2" # Warszawa
}

variable "project_id" {
  type = string
}

resource "google_storage_bucket" "invoices" {
  name     = "${var.project_id}-invoices"
  location = "EU"
}

output "bucket_url" {
  value = google_storage_bucket.invoices.url
}
```

* **`provider`:** wtyczka łącząca Terraforma z API konkretnej chmury (`google`, `azurerm`, `aws`, `kubernetes`).
* **`resource`:** zasób, którym Terraform zarządza (tworzy, aktualizuje, usuwa).
* **`data`:** źródło danych tylko do odczytu (np. pobranie ID istniejącej sieci VPC utworzonej przez inny zespół).
* **`variable` / `output`:** parametryzacja (dev/stage/prod) i eksport wygenerowanych adresów/ID.
* **`module`:** wielokrotnego użytku paczka zasobów (np. firmowy moduł „mikroserwis + baza + alerty”).

---

## 2. Jak działa State (`terraform.tfstate`) — najczęstsze pytanie!

Terraform pamięta, co utworzył w chmurze, w pliku stanu **`terraform.tfstate`** (mapowanie bloków HCL na realne zasoby w GCP/Azure).

* **Remote State:** w zespole **nigdy** nie trzymasz pliku `tfstate` lokalnie na laptopie (ani nie commitujesz go z sekretami do Gita!). Trzymasz go w **GCS Bucket / Azure Storage Account / S3**.
* **State Locking:** gdy dwie osoby uruchomią `terraform apply` jednocześnie, remote backend zakłada blokadę (lock), żeby nie zepsuć infrastruktury równoległymi zmianami.
* **Drift:** sytuacja, w której ktoś ręcznie zmienił ustawienie w konsoli chmurowej i stan w chmurze rozjechał się z kodem HCL — kolejne `terraform plan` wykryje ten rozjazd i będzie chciało przywrócić stan z kodu!

---

## 3. Standardowy workflow (4 komendy)

1. `terraform init` — pobiera providery i konfiguruje backend stanu.
2. `terraform plan` — robi *dry-run*: odświeża stan przez API chmury (zakładając lock na remote state) i pokazuje dokładnie co zostanie dodane (`+`), zmienione (`~`) lub zniszczone (`-`) **bez modyfikowania zasobów w chmurze** (zawsze uruchamiane na Pull Requeście!).
3. `terraform apply` — wprowadza zaplanowane zmiany w chmurze.
4. `terraform destroy` — usuwa zarządzane zasoby (np. czyszczenie środowiska testowego).
