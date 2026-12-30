---
title: Quiz interaktywny — Chmura (AWS/GCP), Kubernetes i Obserwowalność
topic: computer-science
tags:
  - quiz
  - cloud
  - kubernetes
  - observability
updated: 2026-12-30
---

# Quiz: Chmura (AWS/GCP), Kubernetes i Obserwowalność

> [!NOTE]
> **Instrukcja dla Antigravity:** Zadawaj pytania **po jednym**, czekaj na odpowiedź użytkownika, oceń i uzupełnij braki.

---

## Bank pytań (6 pytań)

1. **[AWS vs GCP]** Wymień odpowiedniki usług w **AWS** i **GCP** dla: zarządzanych kontenerów bez K8s, obiektowego storage, managed PostgreSQL oraz kolejek Pub/Sub.
   * *Kryteria:* ECS/Fargate ↔ Cloud Run; S3 ↔ GCS; RDS ↔ Cloud SQL; SQS/SNS ↔ Cloud Pub/Sub.
2. **[Pre-signed URL]** Jak zoptymalizować wgrywanie plików PDF po 100 MB w chmurze, żeby nie obciążać serwerów Spring Boota?
   * *Kryteria:* backend uwierzytelnia i generuje tymczasowy **Pre-signed URL** do S3/GCS, a klient wysyła plik bezpośrednio do storage'u.
3. **[VPC]** Do czego służy podział na Public i Private Subnet, gdzie stoi baza danych, a do czego służy NAT Gateway?
   * *Kryteria:* LB w Public Subnet, backend i baza w Private Subnet (brak publicznego IP); NAT Gateway pozwala podom z Private Subnet wykonywać wychodzące zapytania do internetu.
4. **[K8s Probes]** Czym różni się **Liveness Probe** od **Readiness Probe** i dlaczego w Liveness nie wolno sprawdzać połączenia z bazą danych?
   * *Kryteria:* Readiness wypina pod z ruchu (`Service`), Liveness restartuje kontener; chwilowy problem bazy w Liveness wywoła kaskadowy restart wszystkich podów.
5. **[Graceful Shutdown & OOMKilled]** Jak zapobiec błędom `502` podczas wdrożenia nowej wersji na K8s oraz błędom `OOMKilled` w aplikacji JVM?
   * *Kryteria:* `SIGTERM` + `server.shutdown=graceful` + odpowiedni `terminationGracePeriodSeconds`; na OOMKilled: zostawić zapas pamięci poza Heapem (`-XX:MaxRAMPercentage=75.0`).
6. **[Obserwowalność]** Dlaczego średni czas odpowiedzi endpointu jest mylący, i jak łączymy logi w mikroserwisach?
   * *Kryteria:* średnia ukrywa ogon opóźnień — mierzymy **`p95` i `p99`**; w mikroserwisach propagujemy **`traceId` (`traceparent`)** (OpenTelemetry) w logach JSON i nagłówkach.
