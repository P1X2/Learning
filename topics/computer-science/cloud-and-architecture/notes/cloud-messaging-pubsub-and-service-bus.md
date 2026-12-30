---
title: Messaging w Chmurze — Google Cloud Pub/Sub, Azure Service Bus / Event Hubs i AWS SQS/SNS
topic: computer-science
tags:
  - gcp
  - azure
  - aws
  - pubsub
  - service-bus
updated: 2026-12-30
---

# Messaging w Chmurze: GCP Pub/Sub, Azure Service Bus & Event Hubs

W projektach cloud-native (szczególnie w GCP i Azure) często rezygnuje się z własnego utrzymania klastra Kafki lub RabbitMQ na rzecz **w pełni zarządzanych usług kolejkowych**.

---

## 1. Google Cloud Pub/Sub (GCP)

W pełni serverlessowa, globalna usługa **Pub/Sub** (oddzielenie wydawców od subskrybentów):
* **Topic & Subscription:** wydawca wysyła wiadomość na `Topic`. Dla każdego niezależnego serwisu tworzysz osobną `Subscription` (odpowiednik Consumer Group — wszyscy subskrybenci dostają kopię; wiele podów na jednej subskrypcji dzieli się pracą!).
* **Pull vs Push Subscription:**
  * **Pull (lub StreamingPull):** aplikacja Spring Boot / GKE sama pobiera wiadomości z Pub/Sub.
  * **Push:** Pub/Sub wysyła wiadomość jako żądanie HTTP `POST` bezpośrednio na endpoint np. w **Cloud Run** (świetne do skalowania do zera!).
* **Gwarancje i niezawodność:**
  * Domyślnie **at-least-once** (wymaga idempotentnego konsumenta!). Dostępna też opcja *exactly-once delivery* dla Pull w tym samym regionie.
  * **Ack Deadline:** czas na wysłanie `ACK` (domyślnie 10 s, do max 600 s); brak `ACK` powoduje ponowną dostawę.
  * **Ordering Keys:** opcjonalne zachowanie kolejności dla tego samego klucza (kosztem przepustowości w jednym regionie).
  * **Dead-Letter Topic:** po przekroczeniu `max-delivery-attempts` (np. 5 prób) wiadomość automatycznie ląduje na osobnym topiku DLQ.

---

## 2. Azure Service Bus vs Azure Event Hubs (Azure)

Microsoft Azure rozdziela messaging na dwie wyraźnie różne usługi (bardzo częste pytanie na rozmowach z Azure!):

| Cecha | **Azure Service Bus** (odpowiednik RabbitMQ/SQS+SNS) | **Azure Event Hubs** (odpowiednik Apache Kafka) |
| :--- | :--- | :--- |
| **Przeznaczenie** | Niezawodne wiadomości biznesowe, komendy, transakcje (np. zamówienia, płatności) | Masowy streaming zdarzeń, telemetria, logi (miliony zdarzeń/s) |
| **Model** | **Queues** (1:1) oraz **Topics + Subscriptions** (1:N z filtrami SQL) | Partycjonowany log zdarzeń z offsetami (*Consumer Groups*) |
| **Wbudowane funkcje** | Kolejki FIFO (**Sessions**), **Dead-Letter Queue (DLQ)**, planowane wiadomości (*Scheduled*), detekcja duplikatów | Kompatybilność z protokołem **Apache Kafka API** (często wystarczy zmienić config Spring Kafki!), Capture do Azure Blob/Data Lake |

---

## 3. Wzmianka o AWS: SQS + SNS vs MSK / EventBridge

* **Amazon SQS (Simple Queue Service):** klasyczna kolejka 1:1 (Standard = *at-least-once*, wysoka przepustowość vs FIFO = ścisła kolejność i deduplikacja).
* **Amazon SNS (Simple Notification Service):** Pub/Sub 1:N — klasyczny wzorzec w AWS to **SNS → wiele kolejek SQS** (*fan-out*), żeby każdy mikroserwis miał własną kolejkę z niezależnym retry i DLQ.
* **Amazon MSK:** zarządzana Apache Kafka w AWS.
