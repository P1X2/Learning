---
title: JPA / Hibernate pod spodem — PersistenceContext, N+1, Paginacja
topic: computer-science
tags:
  - jpa
  - hibernate
  - spring-data
updated: 2026-12-30
---

# JPA / Hibernate pod spodem

---

## 1. Cykl życia encji i `PersistenceContext`

* **Stany encji:** `Transient` (nowy obiekt) → `Managed` (śledzony przez `EntityManager`) → `Detached` (po zamknięciu sesji/transakcji) → `Removed`.
* **1st Level Cache:** w obrębie jednej transakcji dwukrotne `findById(1)` wysyła **tylko 1 zapytanie SQL** i zwraca tę samą referencję obiektu.
* **Dirty Checking:** przed `COMMIT` Hibernate porównuje obecny stan encji `Managed` ze snapshotem z chwili pobrania — jeśli zmieniłeś pole setterem, automatycznie wyśle `UPDATE` nawet bez wywołania `repository.save()`! (Dlatego dla metod tylko odczytowych warto dawać `@Transactional(readOnly = true)` — wyłącza dirty checking i oszczędza pamięć/CPU).

---

## 2. Problem N+1 i jak go rozwiązać

* **Objaw:** pobierasz 50 zamówień (`1` `SELECT`), a potem w pętli wołasz `order.getItems()` (leniwa relacja `@OneToMany`). Hibernate strzela `50` dodatkowymi zapytaniami `SELECT ... WHERE order_id = ?` (razem `51`).
* **Rozwiązania:**
  1. **Projekcja DTO** bezpośrednio w JPQL/SQL (najlepsze do widoków tylko do odczytu — pobierasz tylko potrzebne kolumny, zero narzutu encji!).
  2. **`JOIN FETCH`** w `@Query` lub **`@EntityGraph`** (pobiera rodzica i dzieci jednym `JOIN`em).
  3. **`@BatchSize(size = 50)`** — zamiast 50 pojedynczych zapytań robi jedno `WHERE order_id IN (?, ?, ...)`.

---

## 3. Klasyczne pułapki Hibernate

1. **Paginacja (`Pageable`) + `JOIN FETCH` na kolekcji (`@OneToMany`):** SQL zwraca iloczyn kartezjański wierszy, więc baza nie może nałożyć `LIMIT/OFFSET` na liczbę zamówień. Hibernate pobiera **wszystkie dane do RAM-u** i stronicuje w pamięci (`HHH90003004`)! Naprawa: 2 zapytania (najpierw stronicuj po samych ID, potem `JOIN FETCH WHERE id IN (:ids)`).
2. **`FetchType.EAGER` (szczególnie domyślny na `@ManyToOne` / `@OneToOne`!):** w JPA kolekcje (`@OneToMany`, `@ManyToMany`) są już domyślnie `LAZY`, natomiast `@ManyToOne` i `@OneToOne` są **domyślnie `EAGER`**! Zawsze ustawiaj jawnie `FetchType.LAZY` na `@ManyToOne`/`@OneToOne`, nigdy nie zmieniaj kolekcji na `EAGER`, a potrzebne relacje dociągaj świadomie per zapytanie.
3. **Migracje schematu:** zawsze **Flyway** lub **Liquibase** (w testach i na produkcji `spring.jpa.hibernate.ddl-auto=validate`).
