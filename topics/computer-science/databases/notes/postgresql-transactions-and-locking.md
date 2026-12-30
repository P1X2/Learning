---
title: PostgreSQL — ACID, Poziomy Izolacji, Optimistic vs Pessimistic Locking
topic: computer-science
tags:
  - postgresql
  - transactions
  - acid
  - locking
updated: 2026-12-30
---

# PostgreSQL: Transakcje, Izolacja i Lockowanie

---

## 1. ACID i WAL

* **Atomicity:** cała transakcja się udaje albo cała jest wycofana.
* **Consistency:** zachowane więzy integralności (`FOREIGN KEY`, `UNIQUE`, `CHECK`).
* **Isolation:** równoległe transakcje nie psują sobie wyników nawzajem.
* **Durability:** po `COMMIT` dane są trwałe nawet przy zaniku prądu dzięki **WAL (Write-Ahead Log)** — zmiany najpierw lądują sekwencyjnie w dzienniku na dysku, a dopiero potem w docelowych stronach danych.

---

## 2. Poziomy izolacji (MVCC w PostgreSQL)

PostgreSQL realizuje izolację przez **MVCC (Multi-Version Concurrency Control)** — czytelnicy nie blokują pisarzy, a pisarze nie blokują czytelników (każdy widzi odpowiednią wersję snapshotu wiersza).

| Poziom izolacji | Dirty Read | Non-Repeatable Read | Phantom Read | Uwagi w PostgreSQL |
| :--- | :---: | :---: | :---: | :--- |
| `READ COMMITTED` *(domyślny)* | Nie | Możliwe | Możliwe | Każde zapytanie w transakcji widzi świeży snapshot zatwierdzonych danych |
| `REPEATABLE READ` | Nie | Nie | Nie *(w Postgresie!)* | Cała transakcja widzi snapshot z początku transakcji; konflikt zapisu rzuca błąd serializacji (`40001` — trzeba retry!) |
| `SERIALIZABLE` | Nie | Nie | Nie | Najwyższy koszt i częstsze błędy serializacji wymagające ponawiania w aplikacji |

---

## 3. Optimistic vs Pessimistic Locking

* **Optimistic Locking (`@Version`):**
  * Brak blokad przy odczycie. Przy zapisie wykonywane jest `UPDATE ... SET ..., version = version + 1 WHERE id = ? AND version = ?`. Jeśli `0` zaktualizowanych wierszy → `OptimisticLockException`.
  * **Kiedy:** gdy konflikty są rzadkie (edycja profilu, zwykłe zamówienia).
* **Pessimistic Locking (`SELECT ... FOR UPDATE`):**
  * Blokuje wybrane wiersze w bazie do końca transakcji.
  * **Kiedy:** wysoka rywalizacja o ten sam wiersz (ostatnie bilety, saldo portfela).
  * **Uwaga na deadlocki:** jeśli Transakcja 1 blokuje wiersz A i czeka na B, a Transakcja 2 blokuje B i czeka na A → **deadlock**. Zawsze blokuj zasoby w stałej, posortowanej kolejności ID!
