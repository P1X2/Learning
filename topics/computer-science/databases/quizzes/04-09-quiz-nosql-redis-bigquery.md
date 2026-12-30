---
title: Quiz interaktywny — CAP, MongoDB, Cassandra, Redis i BigQuery
topic: computer-science
tags:
  - quiz
  - nosql
  - cassandra
  - mongodb
  - bigquery
updated: 2026-12-30
---

# Quiz: NoSQL, CAP/PACELC, Redis i BigQuery

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj interaktywny quiz HTML (`Generative UI` — radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte **po jednym**, czekaj na odpowiedź użytkownika, oceń ją i pogłęb jeśli trzeba.

---

## Bank pytań (7 pytań)

1. **[CAP i PACELC]** Dlaczego w rozproszonej bazie danych w chmurze nie da się w praktyce zagwarantować „CA” (i co dodaje PACELC do CAP)?
   * *Kryteria:* podziały sieci (`P`) zawsze się zdarzają, więc podczas awarii wybierasz między `C` a `A`; PACELC dopowiada, że w normalnym stanie (`Else`) wybierasz między latencją (`L`) a spójnością (`C`).
2. **[MongoDB]** Kiedy w MongoDB zagnieżdżasz dane w jednym dokumencie (*embedding*), a kiedy robisz referencje między kolekcjami?
   * *Kryteria:* embedding gdy mała/ograniczona liczba i czytane razem (1 odczyt); referencje gdy lista rośnie bez końca (limit **16 MB** BSON) lub dane są współdzielone/niezależnie aktualizowane.
3. **[Cassandra Modelowanie]** Dlaczego w Cassandrze nie projektuje się znormalizowanych tabel z `JOIN`ami, i czym różni się **Partition Key** od **Clustering Key**?
   * *Kryteria:* brak `JOIN`ów, *Query-Driven Modeling* (tabela pod zapytanie); Partition Key wyznacza węzeł w klastrze (obowiązkowy w `WHERE`), Clustering Key ustala sortowanie na dysku wewnątrz partycji.
4. **[Cassandra Hot Partition]** Co jest nie tak z kluczem `PRIMARY KEY ((day), timestamp, event_id)` dla systemu zbierającego logi ze wszystkich serwisów?
   * *Kryteria:* wszystkie dzisiejsze logi trafią do jednej partycji na tym samym zestawie węzłów (*Hot Partition*), niszcząc skalowanie zapisu → trzeba dodać np. `service_name` lub `bucket`.
5. **[Redis — Cache Stampede]** Co to jest *Cache Stampede* i jak mu zapobiec na produkcji?
   * *Kryteria:* jednoczesne wygaśnięcie TTL gorącego klucza powoduje falę równoległych zapytań do DB; ochrona: losowy jitter w TTL, odświeżanie w tle lub *singleflight*/lock.
6. **[BigQuery — Koszty i Składowanie]** Dlaczego `SELECT * FROM events LIMIT 10` na dużej tabeli w BigQuery jest złym pomysłem i jakie 2 mechanizmy optymalizują zapytania w BigQuery?
   * *Kryteria:* składowanie kolumnowe + model opłat za przeskanowane bajty (`SELECT *` czyta wszystkie kolumny, a `LIMIT` nie ogranicza skanu); optymalizacje: **Partitioning** (np. po dacie) i **Clustering** (do 4 kolumn).
7. **[Dobór Bazy]** Do jakiego problemu w tym samym systemie e-commerce użyjesz: PostgreSQL, Redisa, MongoDB/Cassandry i BigQuery?
   * *Kryteria:* Postgres (zamówienia, płatności ACID), Redis (koszyk/sesje/rate limit/cache), MongoDB (katalog produktów o zmiennych atrybutach) lub Cassandra (zdarzenia/logi kliknięć na wielką skalę), BigQuery (analityka i raporty BI).
