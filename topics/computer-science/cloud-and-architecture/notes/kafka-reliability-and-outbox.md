---
title: Kafka — Gwarancje dostarczania, Idempotentność, Outbox Pattern i Saga
topic: computer-science
tags:
  - kafka
  - outbox-pattern
  - idempotency
  - saga
updated: 2026-12-30
---

# Kafka: Niezawodność, Idempotentność i Outbox Pattern

---

## 1. Gwarancje dostarczania

* **At-most-once:** commit offsetu *przed* przetworzeniem (wiadomość może zginąć przy crashu).
* **At-least-once (standard produkcyjny):** producent ma `acks=all` + `enable.idempotence=true`, a konsument robi commit offsetu dopiero *po* udanym przetworzeniu. Wiadomość nie zginie, ale **może pojawić się duplikat** (np. crash tuż przed commitem offsetu).
* **Exactly-once:** transakcje Kafki działają czysto na ścieżce Kafka → Kafka; gdy dochodzi zewnętrzna baza SQL lub HTTP, i tak potrzebujesz idempotentności + Outboxa!

### Idempotentny konsument
Przetworzenie tej samej wiadomości wielokrotnie musi dać ten sam efekt końcowy — np. poprzez zapis `event_id` w tabeli `processed_events` (`UNIQUE`) w **tej samej lokalnej transakcji DB** co zmiana stanu biznesowego.

---

## 2. Transactional Outbox Pattern (rozwiązanie problemu Dual Write)

**Problem:** jeśli robisz `orderRepo.save()` (Postgres) i zaraz potem `kafkaTemplate.send()`, awaria pomiędzy tymi krokami zostawia system w niespójnym stanie!

**Rozwiązanie Outbox:**
1. W **jednej lokalnej transakcji ACID** zapisujesz do bazy zarówno encję `Order`, jak i rekord do tabeli `outbox_events(id, payload, status)`. Albo zapiszą się oba, albo żaden.
2. Osobny proces wypycha rekordy z `outbox_events` na Kafkę:
   * **Polling Publisher:** cykliczne `SELECT ... FOR UPDATE SKIP LOCKED` + publikacja.
   * **CDC (Change Data Capture — Debezium):** czyta dziennik WAL Postgresa i wypycha zdarzenia na Kafkę bez ciągłego odpytywania bazy.

---

## 3. Poison Pill, DLQ i Saga

* **Poison Pill / DLQ:** uszkodzona wiadomość blokowałaby partycję w nieskończoność. Po kilku próbach przez *Retry Topics* trafia na **Dead Letter Queue (DLQ)** do ręcznej inspekcji.
* **Saga:** zamiast powolnego i blokującego 2PC (Two-Phase Commit) w mikroserwisach, dzielisz proces biznesowy na lokalne transakcje + zdarzenia, a w razie błędu na kroku 3 odpalasz **akcje kompensujące** (np. zwrot płatności, zwolnienie rezerwacji).
