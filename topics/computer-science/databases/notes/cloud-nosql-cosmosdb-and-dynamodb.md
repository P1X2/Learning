---
title: Chmurowe bazy NoSQL — Azure Cosmos DB, AWS DynamoDB i GCP Firestore
topic: computer-science
tags:
  - nosql
  - azure
  - cosmos-db
  - dynamodb
  - gcp
updated: 2026-12-30
---

# Chmurowe Bazy NoSQL: Cosmos DB, DynamoDB i Firestore

W projektach opartych o **Azure**, **GCP** lub **AWS** obok Postgresa często pojawiają się zarządzane, bezserwerowe bazy NoSQL z gwarantowanymi jednocyfrowymi opóźnieniami (w ms).

---

## 1. Azure Cosmos DB (Fokus Azure)

* **Czym jest:** globalnie rozproszona, multi-modelowa baza NoSQL w Azure (najczęściej używana z API NoSQL/JSON lub MongoDB API).
* **Skalowanie i koszty — RU/s (*Request Units*):** płacisz za przepustowość (RU/s), a każde zapytanie zużywa określoną liczbę RU. Nieefektywny skan bez klucza partycji potrafi błyskawicznie „zjeść” cały budżet RU/s i wywołać throttling (`429 Too Many Requests`)!
* **Partition Key (kluczowy wybór projektowy!):** tak jak w Cassandrze, zły Partition Key prowadzi do *Hot Partition*. Zawsze wybieraj klucz o wysokiej kardynalności równomiernie rozkładający ruch i pasujący do najczęstszych zapytań (np. `tenantId` lub `customerId`).
* **5 poziomów spójności do wyboru:** od *Strong* (najdroższe/najwolniejsze), przez *Bounded Staleness*, *Session* (domyślny — użytkownik zawsze widzi własne zapisy!), *Consistent Prefix*, aż po *Eventual*.

---

## 2. GCP Firestore & Cloud Bigtable (Fokus GCP)

* **Firestore:** serverlessowa baza dokumentowa (kolekcje → dokumenty) z aktualizacjami *real-time* dla aplikacji web/mobile i lekkich mikroserwisów.
* **Cloud Bigtable:** zarządzana baza szerokokolumnowa (API kompatybilne z HBase) pod gigantyczne obciążenia analityczne/IoT/time-series (odpowiednik Cassandry w pełni zarządzany przez Google).

---

## 3. AWS DynamoDB (Wzmianka)

* **Model danych:** tabela z **Partition Key** (wymagany w `Query`) + opcjonalnym **Sort Key** (pozwala na zapytania zakresowe w obrębie partycji).
* Dodatkowe wzorce wyszukiwania realizuje się przez **GSI (Global Secondary Index)** lub **Single-Table Design** (trzymanie różnych encji w jednej tabeli DynamoDB pod wspólnym Partition Key).
