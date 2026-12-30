---
title: Google Cloud Platform (GCP) — kluczowe usługi dla Java / Kotlin Backend
topic: computer-science
tags:
  - gcp
  - cloud
  - kubernetes
  - bigquery
updated: 2026-12-30
---

# Google Cloud Platform (GCP) dla Backendowca

GCP jest wyjątkowo popularne w nowoczesnych scale-upach, AdTechu, e-commerce i firmach stawiających na **Kotlin/Java + Kubernetes + BigQuery**.

---

## 1. Mapa głównych usług GCP

* **Obliczenia (Compute):**
  * **Cloud Run:** w pełni zarządzane uruchamianie bezstanowych kontenerów (Docker). Automatycznie skaluje **instancje kontenerów** od **0 do N** pod ruch HTTP — idealne dla lekkich mikroserwisów i webhooków (uwaga na czas startu JVM przy skali od 0 — pomaga `min-instances=1` lub GraalVM Native).
  * **GKE (Google Kubernetes Engine):** wzorcowy zarządzany Kubernetes (tryb *Standard* lub w pełni bezobsługowy *Autopilot*).
  * **Cloud Run functions:** lekkie funkcje zdarzeniowe (FaaS).
* **Dane i Storage:**
  * **Cloud SQL:** zarządzany PostgreSQL / MySQL (automatyczne backupy, HA, Read Replicas) oraz **AlloyDB** (wysokowydajny Postgres od Google).
  * **Cloud Storage (GCS):** obiektowy storage na pliki, faktury, eksporty; używaj **Signed URLs** do bezpośrednich uploadów z frontu.
  * **BigQuery:** serverlessowa hurtownia analityczna (kolumnowa, partycjonowanie + klastrowanie — szczegóły w [`09-bigquery-and-olap.md`](../../databases/notes/09-bigquery-and-olap.md)).
  * **Firestore** (dokumentowa NoSQL) i **Cloud Bigtable** (szerokokolumnowa pod gigantyczne strumienie, API HBase).
  * **Memorystore:** zarządzany Redis.
* **Messaging:** **Cloud Pub/Sub** (szczegóły w [`11-cloud-messaging-pubsub-and-service-bus.md`](11-cloud-messaging-pubsub-and-service-bus.md)) oraz **Cloud Tasks** (kolejkowanie konkretnych wywołań HTTP z opóźnieniem i rate limitem).
* **Bezpieczeństwo i Sieć:**
  * **IAM & Workload Identity:** w GKE przypinasz Kubernetes ServiceAccount do GCP ServiceAccount — brak ręcznych plików JSON z kluczami prywatnymi!
  * **Secret Manager:** wersjonowane sekrety (hasła DB, klucze API).
  * **VPC + Cloud NAT:** serwisy i Cloud SQL w sieci prywatnej, ruch wychodzący przez Cloud NAT, ruch przychodzący przez Cloud Load Balancing + Cloud Armor (WAF/DDoS).
