---
title: Quiz interaktywny — Apache Kafka i Architektura Event-Driven
topic: computer-science
tags:
  - quiz
  - kafka
  - outbox-pattern
updated: 2026-12-30
---

# Quiz: Apache Kafka i Event-Driven Architecture

> [!NOTE]
> **Instrukcja dla Antigravity:** Zadawaj pytania **po jednym**, czekaj na odpowiedź użytkownika i oceń ją przed przejściem dalej.

---

## Bank pytań (6 pytań)

1. **[Partycje i kolejność]** Topik ma 4 partycje, a Ty uruchamiasz 6 podów mikroserwisu w tej samej Consumer Group. Ile podów czyta wiadomości i jak zagwarantować kolejność zdarzeń dla jednego zamówienia?
   * *Kryteria:* 4 pody aktywne, 2 bezczynne; kolejność gwarantowana tylko w obrębie 1 partycji dzięki podaniu `orderId` jako Message Key.
2. **[Dwa serwisy]** Co musisz zrobić, jeśli `BillingService` i `AnalyticsService` mają niezależnie otrzymać każdą wiadomość z tego samego topiku Kafki?
   * *Kryteria:* nadać im różne `group.id` (różne Consumer Groups).
3. **[At-least-once i Idempotentność]** Dlaczego standardem na produkcji jest *at-least-once* zamiast *exactly-once*, i jak radzimy sobie z duplikatami po stronie konsumenta?
   * *Kryteria:* *exactly-once* nie obejmuje zewnętrznych baz/HTTP; *at-least-once* (`acks=all`, commit offsetu po przetworzeniu) wymaga **idempotentnego konsumenta** (np. tabela `processed_events` z `UNIQUE` w tej samej transakcji DB).
4. **[Dual Write i Outbox]** Dlaczego `repo.save()` + `kafkaTemplate.send()` jest błędem architektonicznym i jak rozwiązuje to Transactional Outbox Pattern?
   * *Kryteria:* brak rozproszonej transakcji między DB a Kafką grozi niespójnością; Outbox zapisuje stan + event do tabeli `outbox` w jednej lokalnej transakcji ACID, a osobny publisher/Debezium (CDC) wypycha na Kafkę.
5. **[Poison Pill i DLQ]** Co się stanie, jeśli na partycji trafi się uszkodzona wiadomość rzucająca wyjątek deserializacji, i jak się przed tym chronimy?
   * *Kryteria:* blokuje partycję (nieskończone retry); rozwiązanie: retry topics z limitem prób + **DLQ (Dead Letter Queue)** + alert.
6. **[Saga]** Jak w mikroserwisach utrzymujemy spójność wieloetapowego procesu (np. Lot + Hotel + Płatność) bez użycia blokujących transakcji 2PC?
   * *Kryteria:* wzorzec **Saga** (lokalne transakcje + zdarzenia + **akcje kompensujące** cofające wcześniejsze kroki przy błędzie).
