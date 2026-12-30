---
title: Przewodnik System Design na rozmowy rekrutacyjne
topic: computer-science
tags:
  - system-design
  - architecture
  - interviews
updated: 2026-12-30
---

# Przewodnik System Design na rozmowy (45 minut)

Na poziomie Mid / wczesny Senior rozmowa z System Design nie sprawdza pamięci encyklopedycznej, tylko **strukturę myślenia**, umiejętność zadania właściwych pytań przed projektowaniem oraz świadomość kompromisów (*trade-offs*).

---

## Stały schemat 45-minutowej rozmowy (5 kroków)

1. **Doprecyzowanie wymagań (5 min):**
   * *Funkcjonalne:* 3–4 główne akcje użytkownika (resztę świadomie odetnij).
   * *Niefunkcjonalne:* skala (DAU, QPS odczytu vs zapisu), wymagana latencja, spójność (*strong* vs *eventual consistency*).
   * *Szybkie szacunki:* czy system jest **read-heavy** czy **write-heavy**?
2. **API i model danych (5–7 min):**
   * Szkic 2–3 kluczowych endpointów (REST / gRPC / WebSocket).
   * Wybór bazy (PostgreSQL vs MongoDB vs Cassandra vs BigQuery — patrz [macierz decyzji](../../databases/notes/09-bigquery-and-olap.md)) i główne encje.
3. **High-Level Design — architektura ogólna (10–12 min):**
   * Klient → DNS/CDN → Load Balancer / API Gateway → Serwisy → Cache (Redis) / Baza / Kolejka (Kafka).
4. **Deep Dive — 2–3 najtrudniejsze punkty (15 min):**
   * Partycjonowanie / Sharding, Read Replicas, **Idempotentność** (`Idempotency-Key`), **Transactional Outbox**, Rate Limiting, Cache-Aside + ochrona przed *cache stampede*, Optimistic vs Pessimistic locking.
5. **Podsumowanie, monitoring i wąskie gardła (3–5 min):**
   * Co padnie pierwsze przy 10x większym ruchu? Metryki `p95`/`p99`, error rate, Kafka consumer lag.

---

## 6 obowiązkowych case'ów do przećwiczenia (Miesiąc 4)

| # | Zadanie | Kluczowe elementy do omówienia | Powiązane notatki w CS |
| :--- | :--- | :--- | :--- |
| 1 | **URL Shortener** (bit.ly) | Base62 vs losowe ID i kolizje, read-heavy cache w Redisie, kody HTTP 301 vs 302, analityka asynchronicznie | [HTTP/TLS](../../networking-containers-and-os/notes/03-http-https-and-tls.md), [Redis](../../databases/notes/05-redis-in-memory.md) |
| 2 | **Rate Limiter** | Algorytmy Token Bucket / Sliding Window w Redisie (atomowość Lua), umieszczenie na API Gateway, nagłówki `429` | [Redis](../../databases/notes/05-redis-in-memory.md), [Proxy & LB](../../networking-containers-and-os/notes/04-reverse-proxy-lb-cors-grpc.md) |
| 3 | **System powiadomień** (Email / Push / SMS) | Kolejkowanie na Kafce (osobne topiki na kanały/priorytety), retries + exponential backoff, DLQ, idempotentność | [Kafka Niezawodność](../../cloud-and-architecture/notes/13-kafka-reliability-and-outbox.md) |
| 4 | **System płatności / rezerwacji** | Podwójny klik (`Idempotency-Key`), transakcje ACID w Postgresie, **Transactional Outbox**, stany zlecenia | [Transakcje PostgreSQL](../../databases/notes/02-postgresql-transactions-and-locking.md), [Kafka Outbox](../../cloud-and-architecture/notes/13-kafka-reliability-and-outbox.md) |
| 5 | **News Feed / Chat** | Fan-out on write vs fan-out on read (celebryci), WebSockets, paginacja kursorowa (dlaczego nie `OFFSET`) | [Indeksy PostgreSQL](../../databases/notes/01-postgresql-indexes-and-explain.md), [Cassandra](../../databases/notes/07-apache-cassandra.md) |
| 6 | **System analityki zdarzeń / Log Pipeline** | Szybki ingest przez Kafkę / Event Hubs / Pub/Sub, warstwa hot vs cold (GCS/Blob/S3), hurtownia kolumnowa (**BigQuery**) do zapytań | [BigQuery](../../databases/notes/09-bigquery-and-olap.md), [Porównanie chmur](../../cloud-and-architecture/notes/03-cloud-comparison-gcp-azure-aws.md) |
