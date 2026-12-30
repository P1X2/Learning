---
title: Apache Kafka — architektura, partycje, offsety i Consumer Groups
topic: computer-science
tags:
  - kafka
  - messaging
  - event-driven
updated: 2026-12-30
---

# Apache Kafka: Podstawy Architektury

Kafka to **rozproszony, trwały dziennik zdarzeń (Distributed Commit Log)**, a nie tradycyjna kolejka usuwająca wiadomość zaraz po odczycie.

---

## 1. Topic, Partycja i Klucz wiadomości

* **Topic:** logiczny kanał zdarzeń (np. `orders.events`).
* **Partition (Partycja):** fizyczny podział topiku na uporządkowane segmenty.
  * **Kolejność wiadomości jest gwarantowana WYŁĄCZNIE w obrębie jednej partycji!**
  * Jeśli wyślesz wiadomość z kluczem **`Message Key = orderId`**, Kafka policzy `hash(orderId) % numPartitions` i skieruje wszystkie zdarzenia tego zamówienia zawsze do **tej samej partycji** (zachowując kolejność `Created → Paid → Shipped`).

---

## 2. Offset i Consumer Group

* **Offset:** rosnący numer kolejny zdarzenia na partycji. Kafka pamięta offset konsumenta w wewnętrznym topiku `__consumer_offsets` — dzięki temu można cofnąć offset i zrobić **replay** zdarzeń historycznych.
* **Consumer Group (`group.id`):**
  * W ramach **jednej** grupy każdą partycję może czytać **maksymalnie 1 konsument**.
  * Masz `4` partycje i `6` podów tego samego serwisu w jednej grupie → `2` pody stoją bezczynnie!
  * Dwa różne serwisy (`BillingService`, `AnalyticsService`) potrzebujące tych samych zdarzeń muszą mieć **różne `group.id`**.
* **Rebalancing:** przetasowanie przypisania partycji do konsumentów przy starcie/awarii poda. Jeśli przetwarzanie jednej wiadomości przekroczy `max.poll.interval.ms`, broker wyrzuci konsumenta z grupy i wywoła rebalancing!
