---
title: Quiz interaktywny — RabbitMQ, Redis Messaging, GCP Pub/Sub i Azure Service Bus
topic: computer-science
tags:
  - quiz
  - messaging
  - rabbitmq
  - redis
  - pubsub
  - azure
updated: 2026-12-30
---

# Quiz: Messaging poza Kafką (RabbitMQ, Redis, Pub/Sub, Azure)

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj quiz HTML (radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte po jednym i oceniaj odpowiedź wg kryteriów.

---

## Bank pytań (7 pytań)

1. **[RabbitMQ vs Kafka]** Jaka jest fundamentalna różnica w tym, co dzieje się z wiadomością po jej poprawnym przeczytaniu przez konsumenta w RabbitMQ a w Kafce?
   * *Kryteria:* RabbitMQ usuwa wiadomość po `ACK`; Kafka trzyma ją na dysku przez czas retencji (możliwy replay przez cofnięcie offsetu).
2. **[RabbitMQ Exchange]** W RabbitMQ masz routing keys `order.eu.paid` oraz `order.us.created`. Jaki typ Exchange wybierzesz i jakim wzorcem zbindować kolejkę łapiącą wszystkie zdarzenia z regionu `eu`?
   * *Kryteria:* `TopicExchange` ze wzorcem `order.eu.#` (lub `order.eu.*` dla dokładnie 1 słowa po `eu`).
3. **[RabbitMQ DLX]** Co się stanie, jeśli konsument w RabbitMQ dostaje błędny JSON (*poison pill*) i domyślnie robi `requeue = true` przy wyjątku? Jak temu zapobiec?
   * *Kryteria:* nieskończona pętla ponawiania blokująca zasoby; zapobiega się konfigurując limit prób + `requeue = false` i przerzucając wiadomość przez **Dead Letter Exchange (DLX)** do kolejki **DLQ**.
4. **[Redis Pub/Sub vs Streams]** Dlaczego klasyczny **Redis Pub/Sub** NIE nadaje się do przekazywania ważnych zdarzeń biznesowych (np. „wystaw fakturę”), i czym różni się od **Redis Streams**?
   * *Kryteria:* Pub/Sub to *fire-and-forget* (brak persystencji, brak historii — podczas restartu konsumenta wiadomości przepadają); **Redis Streams** to trwały log z `Consumer Groups`, `XACK` i listą *Pending* (`PEL`).
5. **[GCP Pub/Sub]** Czym różni się subskrypcja **Pull** od **Push** w Google Cloud Pub/Sub, i kiedy szczególnie dobrze sprawdza się **Push**?
   * *Kryteria:* Pull = serwis sam pobiera wiadomości; Push = Pub/Sub wywołuje endpoint HTTP `POST` (idealne dla **Cloud Run** skalowanego do zera).
6. **[Azure Service Bus vs Event Hubs]** W środowisku Azure budujesz system przetwarzania płatności (kolejka komend z DLQ i FIFO) oraz osobny pipeline telemetrii z miliona urządzeń IoT. Gdzie użyjesz **Service Bus**, a gdzie **Event Hubs**?
   * *Kryteria:* płatności = **Azure Service Bus** (kolejki/topiki biznesowe, Sessions FIFO, DLQ); telemetria IoT = **Azure Event Hubs** (masowy partycjonowany log streamingowy kompatybilny z API Kafki).
7. **[Cloud Messaging Gwarancje]** Zarówno GCP Pub/Sub, jak i Azure Service Bus czy AWS SQS domyślnie gwarantują *at-least-once*. Co to wymusza na kodzie Twojego konsumenta w Spring Boot?
   * *Kryteria:* konsument musi być **idempotentny** (ponowne przetworzenie tej samej wiadomości nie może dublować efektu biznesowego).
