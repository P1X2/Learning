---
title: Google BigQuery, OLTP vs OLAP i Macierz Wyboru Bazy Danych
topic: computer-science
tags:
  - bigquery
  - olap
  - oltp
  - databases
updated: 2026-12-30
---

# Google BigQuery, OLTP vs OLAP i Macierz Wyboru Bazy

---

## 1. OLTP vs OLAP (Składowanie wierszowe vs kolumnowe)

* **OLTP (PostgreSQL, MySQL):** bieżące operacje aplikacji (zamówienia, przelewy). Składowanie **wierszowe** — wszystkie kolumny jednego wiersza leżą obok siebie na dysku → szybki zapis i pobranie całego rekordu po `id`.
* **OLAP (Google BigQuery, Snowflake, ClickHouse):** raportowanie i analityka na miliardach zdarzeń. Składowanie **kolumnowe** — wartości jednej kolumny leżą obok siebie → świetna kompresja i czytanie wyłącznie tych kolumn, które wymieniłeś w `SELECT`.

---

## 2. Google BigQuery w praktyce

**BigQuery** to serverlessowa hurtownia danych w GCP rozdzielająca warstwę obliczeniową (**Dremel**) od przechowywania (**Colossus**).

* **Model kosztów i pułapka `SELECT *`:** w trybie *on-demand* płacisz za ilość **przeskanowanych bajtów**! `SELECT *` czyta wszystkie kolumny (nawet jeśli masz `LIMIT 10`!). Zawsze wymieniaj tylko potrzebne kolumny.
* **Dwie kluczowe optymalizacje w BigQuery:**
  1. **Partitioning (Partycjonowanie):** dzielenie tabeli na fizyczne segmenty (np. po dacie `DATE(created_at)`). Filtr `WHERE created_at >= '2026-12-01'` pomija starsze partycje (*partition pruning*) — tnie koszt i czas o 90%+.
  2. **Clustering (Klastrowanie):** sortowanie danych wewnątrz partycji po max 4 kolumnach (np. `country`, `merchant_id`) — przyspiesza filtrowanie o wysokiej kardynalności.
* **Czego BigQuery NIE robi dobrze:** nie jest bazą pod REST API aplikacji (wysoka latencja pojedynczego zapytania rzędu setek ms/sekund, brak tradycyjnych indeksów punktowych, nieoptymalne częste `UPDATE`/`DELETE` pojedynczych wierszy).

---

## 3. Macierz doboru bazy danych na rozmowy

| Potrzeba biznesowa | Wybór | Uzasadnienie |
| :--- | :--- | :--- |
| Płatności, zamówienia, relacje, pełne ACID | **PostgreSQL** | Relacje, silna spójność, dojrzałe indeksy |
| Elastyczne dokumenty JSON, katalog produktów, CMS | **MongoDB** | Brak sztywnego schematu, szybki odczyt całych agregatów |
| Masowe zapisy time-series/IoT/logów, brak SPOF | **Apache Cassandra** | Architektura masterless, liniowe skalowanie zapisu |
| Cache < 1 ms, sesje, rate limiter, leaderboardy | **Redis** | Pamięć RAM + struktury `ZSET`/atomowe operacje |
| Raporty BI, agregacje na terabajtach zdarzeń | **BigQuery / ClickHouse** | Składowanie kolumnowe, partycjonowanie |
| Wyszukiwarka pełnotekstowa z literówkami i fasetkami | **Elasticsearch / OpenSearch** | Odwrócony indeks (*Inverted Index*) |
