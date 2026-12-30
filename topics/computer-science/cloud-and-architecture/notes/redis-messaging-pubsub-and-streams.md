---
title: Redis jako Messaging — Pub/Sub vs Redis Streams
topic: computer-science
tags:
  - redis
  - messaging
  - streams
  - pubsub
updated: 2026-12-30
---

# Redis jako Messaging: Pub/Sub vs Redis Streams

Wielu developerów wie, że Redis służy do cache'owania, ale w ogłoszeniach i systemach średniej skali pojawia się także jako **lekki mechanizm komunikacji asynchronicznej**. Kluczowe na rozmowie jest rozróżnienie **Pub/Sub** od **Redis Streams**!

---

## 1. Redis Pub/Sub (Fire-and-Forget!)

* **Jak działa:** wydawca wykonuje `PUBLISH chat:room1 "hello"`, a wszyscy aktualnie połączeni subskrybenci (`SUBSCRIBE chat:room1`) natychmiast dostają wiadomość.
* **Krytyczna wada (częsta pułapka!):** **brak trwałości (persystencji) i brak historii!**
  * Jeśli Twój mikroserwis restartuje się przez 3 sekundy podczas deployu i nikt w tej chwili nie słucha — **wszystkie opublikowane wiadomości przepadają bezpowrotnie!**
  * Brak `ACK`, brak ponawiania przy błędzie, brak gwarancji dostarczenia.
* **Kiedy ma sens:** powiadomienia *real-time* w pamięci, gdzie utrata pojedynczego zdarzenia nie boli (np. odświeżenie lokalnego cache'u innych instancji, wskaźnik „użytkownik pisze...” w czacie).

---

## 2. Redis Streams (Od Redis 5.0 — „Mini-Kafka w RAM”)

* **Jak działa:** trwały, append-only log zdarzeń w Redisie (`XADD`). Każdy wpis dostaje unikalne ID oparte na czasie (`1703970000000-0`).
* **Co daje względem Pub/Sub:**
  1. **Historia i persystencja:** wiadomości zostają w strumieniu (z limitem `MAXLEN`), więc konsument po restarcie czyta zaległe wpisy.
  2. **Consumer Groups (`XGROUP CREATE`, `XREADGROUP`):** wiele instancji serwisu dzieli między siebie wiadomości z tego samego strumienia (jak w Kafce/RabbitMQ!).
  3. **Potwierdzenia (`XACK`) i Pending Entries List (PEL):** jeśli konsument padnie przed wysłaniem `XACK`, wiadomość zostaje na liście *Pending* i inny worker może ją przejąć (`XAUTOCLAIM`).

---

## 3. Kiedy Redis Streams zamiast Kafki/Rabbita?

* **Plusy:** gdy masz już Redisa w infrastrukturze i potrzebujesz prostego, szybkiego kolejkowania w małej/średniej skali bez stawiania ciężkiego klastra Kafki.
* **Limity:** Redis trzyma dane głównie w **RAM-ie** (kosztowne przy wielodniowej retencji gigabajtów logów!) i ma słabsze gwarancje trwałości przy awarii węzła niż Kafka z `acks=all` czy RabbitMQ Quorum Queues. Do krytycznych zdarzeń finansowych i wielkich strumieni wybieraj **Kafkę / Pub/Sub chmurowy / RabbitMQ**.
