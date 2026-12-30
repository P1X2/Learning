---
title: Obserwowalność — Logi strukturalne, Metryki (p95/p99) i Distributed Tracing
topic: computer-science
tags:
  - observability
  - opentelemetry
  - prometheus
  - logging
updated: 2026-12-30
---

# Obserwowalność: Logi, Metryki i Tracing

Na produkcji nie masz debugera — diagnozujesz problemy za pomocą **trzech filarów obserwowalności**.

---

## 1. Logi strukturalne (JSON na `stdout`)

* Kontenery nie zapisują logów do plików na dysku — wypisują JSON na `stdout`, skąd zbiera je agent klastra (np. FluentBit → Loki / Elasticsearch / Cloud Logging).
* Każdy wpis powinien mieć pola: `timestamp`, `level`, `service`, `traceId`, `spanId`. **Nigdy** nie loguj haseł, tokenów JWT ani danych wrażliwych (PII).

---

## 2. Metryki (Micrometer + Prometheus + Grafana)

* **Dlaczego średnia kłamie?** Jeśli 95% zapytań trwa 20 ms, a 5% wisi po 5 sekund, średnia wynosi ~270 ms i wygląda „akceptowalnie”, choć co dwudziesty klient widzi zacięcie! Zawsze mierz **percentyle `p95` i `p99`**.
* **RED Metrics** (dla każdego endpointu HTTP): **R**ate (req/s), **E**rrors (% 5xx), **D**uration (`p95`/`p99`).
* Plus metryki infrastrukturalne JVM: pauzy GC, zajętość puli **HikariCP** (czy wątki czekają na połączenie DB!), **Kafka Consumer Lag** (czy konsument nadąża za producentem).

---

## 3. Distributed Tracing (OpenTelemetry)

W mikroserwisach jeden request przechodzi przez API Gateway → `OrderService` → `PaymentService` → Kafkę → `NotificationService`. Nagłówek **`traceparent` (`traceId`)** propagowany przez HTTP i nagłówki Kafki pozwala w Jaegerze / Tempo / GCP Trace zobaczyć cały wykres czasowy (*waterfall*) i od razu wskazać serwis powodujący opóźnienie.
