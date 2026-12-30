# Zadanie 01: Indeksy B-Tree i `EXPLAIN ANALYZE` w PostgreSQL

**Dziedzina:** Bazy Danych (PostgreSQL)

---

## Treść
Uruchom PostgreSQL w Dockerze (`docker run -e POSTGRES_PASSWORD=postgres -p 5432:5432 -d postgres:16`), utwórz tabelę `orders(id, customer_id, status, created_at, total_amount)` i zasil ją 200 000 losowych wierszy (np. przez `generate_series`).

## Kroki do wykonania
1. Wykonaj `EXPLAIN ANALYZE SELECT * FROM orders WHERE customer_id = 42 AND status = 'PAID';` bez żadnego indeksu — zanotuj czas wykonania i `Seq Scan`.
2. Utwórz indeks złożony `(customer_id, status)` i porównaj plany wykonania dla:
   * `WHERE customer_id = 42 AND status = 'PAID'`
   * `WHERE customer_id = 42`
   * `WHERE status = 'PAID'` (zwróć uwagę na regułę lewego prefiksu!).
3. Utwórz **Partial Index** tylko dla rzadkiego statusu `WHERE status = 'FAILED'` i porównaj rozmiar obu indeksów przez `\di+` w `psql`.
