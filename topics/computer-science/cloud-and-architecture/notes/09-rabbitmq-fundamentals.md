---
title: RabbitMQ — Exchange, Routing Keys, DLX/DLQ i porównanie z Kafką
topic: computer-science
tags:
  - rabbitmq
  - messaging
  - amqp
  - microservices
updated: 2026-12-30
---

# RabbitMQ (Message Broker AMQP)

**RabbitMQ** to klasyczny **Smart Broker / Dumb Consumer** oparty o protokół **AMQP 0-9-1**. W przeciwieństwie do Kafki (trwałego logu), RabbitMQ zarządza kolejkami w imieniu konsumentów i **usuwa wiadomość z kolejki po otrzymaniu potwierdzenia (`ACK`)**.

---

## 1. Architektura: Producer → Exchange → Binding → Queue → Consumer

W RabbitMQ producent **nigdy nie wysyła wiadomości bezpośrednio do kolejki** — wysyła ją do **Exchange** wraz z `routingKey`, a Exchange kieruje ją do odpowiednich kolejek według reguł (**Bindings**).

### 4 typy Exchange (bardzo częste pytanie!)
| Typ Exchange | Jak kieruje wiadomości? | Typowe użycie |
| :--- | :--- | :--- |
| **`Direct`** | Dokładne dopasowanie `routingKey == bindingKey` | Kolejki zadań (np. `email.send` trafia tylko do kolejki maili) |
| **`Fanout`** | Rozsyła kopię do **wszystkich** podpiętych kolejek (ignoruje `routingKey`) | Broadcast zdarzenia do wielu niezależnych mikroserwisów |
| **`Topic`** | Dopasowanie po wzorcach z kropkami: `*` (dokładnie 1 słowo), `#` (0 lub więcej słów) | Np. `orders.eu.#` łapie `orders.eu.created` i `orders.eu.paid` |
| **`Headers`** | Kierowanie po nagłówkach wiadomości zamiast po `routingKey` | Rzadziej używane (bardziej złożone reguły) |

---

## 2. Niezawodność w RabbitMQ

* **Manual `ACK` / `NACK` / `Reject`:** konsument powinien wysyłać `ACK` dopiero **po** zapisaniu zmian w bazie. Jeśli aplikacja padnie w trakcie przetwarzania bez `ACK`, RabbitMQ odda wiadomość innemu konsumentowi.
* **Prefetch Count (QoS):** mówi brokerowi, ile niepotwierdzonych wiadomości może naraz wysłać do jednego konsumenta (np. `prefetch = 10`), żeby jeden szybki lub zablokowany pod nie zabrał wszystkich zadań.
* **Dead Letter Exchange (DLX) / DLQ:** jeśli konsument odrzuci wiadomość (`NACK` z `requeue = false`) albo wygaśnie jej TTL, RabbitMQ automatycznie przerzuca ją na skonfigurowany `x-dead-letter-exchange` → kolejka **DLQ** (zapobiega nieskończonej pętli *poison pill*).
* **Trwałość:** zarówno kolejka (`durable = true`), jak i sama wiadomość (`deliveryMode = 2` / persistent) muszą być oznaczone jako trwałe, żeby przetrwać restart brokera.
* **Publisher Confirms:** po stronie producenta samo `send()` nie gwarantuje, że broker przyjął wiadomość — włączasz *Publisher Confirms*, żeby RabbitMQ potwierdził zapis.

---

## 3. Typy kolejek w RabbitMQ (Classic vs Quorum vs Streams)

| Typ kolejki | Jak działa? | Kiedy używać? |
| :--- | :--- | :--- |
| **`Classic`** (`x-queue-type: classic`) | Pojedynczy węzeł (brak replikacji — *Classic Mirrored Queues* zostały usunięte w RabbitMQ 4.0!) | Tymczasowe/nietrwałe kolejki, prosty pojedynczy broker, `exclusive` / `auto-delete` |
| **`Quorum`** (`x-queue-type: quorum`) | Replikowana w klastrze algorytmem konsensusu **Raft**; wbudowany licznik prób `x-delivery-limit` (ochrona przed *poison pill*!) | **Domyślny standard produkcyjny** dla ważnych kolejek roboczych w klastrze HA |
| **`Stream`** (`x-queue-type: stream`) | Trwały, append-only log (od RabbitMQ 3.9); wiadomość **nie znika** po odczycie, konsument może zrobić **replay** po offsecie | Duży fan-out, bardzo wysoka przepustowość lub potrzeba ponownego odczytu historii |

* **Wzorzec opóźnionego Retry (TTL + DLX):** zanim przerzucisz wiadomość na końcową `DLQ`, kierujesz ją do pomocniczej kolejki `orders.retry` z `x-message-ttl` (np. 30 s) i bez aktywnego konsumenta — po wygaśnięciu TTL wraca przez DLX do kolejki głównej. *(W Quorum Queues licznik prób `x-delivery-limit` automatycznie przerywa pętlę i przenosi wiadomość na DLQ).*

---

## 4. RabbitMQ vs Apache Kafka — kiedy co wybrać?

| Kryterium | **RabbitMQ** | **Apache Kafka** |
| :--- | :--- | :--- |
| **Model** | Klasyczna kolejka zadań (*Push* do konsumenta) | Rozproszony log zdarzeń (*Pull* przez konsumenta) |
| **Po przeczytaniu** | Wiadomość znika po `ACK` | Zostaje na dysku przez czas retencji (dni/tygodnie) — możliwy **replay**! |
| **Routing** | Bardzo elastyczny (Direct/Topic/Fanout, priorytety, TTL per wiadomość) | Prosty (topik + klucz partycji) |
| **Kolejność** | Trudna przy wielu konsumentach na jednej kolejce | Ścisła w ramach **partycji** przy `Message Key` |
| **Skala / Przepustowość** | Dziesiątki tys. msg/s, świetny do złożonych kolejek roboczych i RPC | Setki tys. – miliony zdarzeń/s, event sourcing, streaming danych |
