---
title: Quiz interaktywny — SQL, PostgreSQL i JPA/Hibernate
topic: computer-science
tags:
  - quiz
  - postgresql
  - jpa
  - sql
updated: 2026-12-30
---

# Quiz: PostgreSQL, Indeksy, Transakcje i JPA

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj interaktywny quiz HTML (`Generative UI` — radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte **po jednym**, czekaj na odpowiedź użytkownika, oceń ją i wyjaśnij braki przed kolejnym pytaniem.

---

## Bank pytań (7 pytań)

1. **[Indeksy złożone]** Masz indeks `ON orders(user_id, status)`. Czy przyspieszy zapytanie `WHERE status = 'NEW'`? A jakie zapytania przyspieszy?
   * *Kryteria:* reguła lewego prefiksu B-Tree; nie przyspieszy samego `status`, przyspieszy `user_id = ?` oraz `user_id = ? AND status = ?`.
2. **[Partial Index]** Kiedy warto utworzyć indeks częściowy (`WHERE status = 'FAILED'`) zamiast zwykłego indeksu na kolumnie `status`?
   * *Kryteria:* niska selektywność większości wartości vs rzadki przypadek (np. 1% rekordów), mniejszy rozmiar indeksu i brak spowolnienia zapisu pozostałych 99% wierszy.
3. **[Poziomy izolacji]** Jaki jest domyślny poziom izolacji w PostgreSQL, jak działa tam MVCC i czym różni się od `REPEATABLE READ`?
   * *Kryteria:* `READ COMMITTED`; czytelnicy nie blokują pisarzy (snapshoty); w `REPEATABLE READ` cała transakcja widzi snapshot z chwili pierwszego zapytania i rzuca `40001` przy konflikcie zapisu tego samego wiersza (ale nadal dopuszcza *Write Skew*, przed którym chroni dopiero `SERIALIZABLE` / SSI).
4. **[Locking]** System sprzedaży biletów: 5000 osób próbuje kupić ostatnie 10 miejsc naraz. Wybierasz Optimistic czy Pessimistic locking? Dlaczego?
   * *Kryteria:* Pessimistic (`SELECT ... FOR UPDATE`) albo atomowy `UPDATE ... WHERE status = 'FREE'`; Optimistic wywołałoby lawinę `OptimisticLockException` i retry storms.
5. **[JPA Dirty Checking]** Pobierasz encję w metodzie `@Transactional`, zmieniasz jedno pole przez setter i **nie** wołasz `repository.save()`. Czy zmiana trafi do bazy?
   * *Kryteria:* tak — encja jest w stanie `Managed` w `PersistenceContext`, Hibernate przed `COMMIT` robi *dirty checking* i sam wysyła `UPDATE`.
6. **[Problem N+1]** Wyjaśnij problem N+1 w Hibernate i podaj 3 sposoby jego rozwiązania.
   * *Kryteria:* 1 zapytanie o listę rodziców + N zapytań o leniwe relacje w pętli; rozwiązania: projekcja DTO, `JOIN FETCH` / `@EntityGraph`, `@BatchSize`.
7. **[Paginacja + JOIN FETCH]** Dlaczego połączenie `@Query("SELECT o FROM Order o JOIN FETCH o.items")` z `Pageable` grozi `OutOfMemoryError` na produkcji?
   * *Kryteria:* złączenie kolekcji `@OneToMany` mnoży wiersze SQL, więc SQL `LIMIT` nie może poprawnie stronicować rodziców — Hibernate ładuje całą tabelę do RAM i stronicuje w pamięci (`HHH90003004`).
