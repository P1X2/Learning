---
title: PostgreSQL — Indeksy B-Tree, złożone, Partial i EXPLAIN ANALYZE
topic: computer-science
tags:
  - postgresql
  - sql
  - indexes
  - performance
updated: 2026-12-30
---

# PostgreSQL: Indeksy i `EXPLAIN ANALYZE`

---

## 1. Jak działa indeks B-Tree?

* Domyślny typ indeksu w PostgreSQL to **B-Tree** (zbalansowane drzewo przeszukiwań przechowujące posortowane klucze + fizyczne wskaźniki *TID* do wierszy w tabeli).
* Zamiast czytać całą tabelę od góry do dołu ($O(n)$ — `Seq Scan`), baza schodzi po drzewie w **$O(\log n)$**.

### Indeks złożony `(col_a, col_b)` — reguła lewego prefiksu
Indeks jest posortowany najpierw po `col_a`, a dla identycznych `col_a` po `col_b`:
* Działa świetnie dla: `WHERE col_a = ?` oraz `WHERE col_a = ? AND col_b = ?`.
* **Nie zadziała** efektywnie dla samego `WHERE col_b = ?`!
* **Kolejność kolumn:** przy zapytaniach łączących równość i zakres (np. `WHERE status = 'PAID' AND created_at > '2026-01-01'`), kolumna z równością (`=`) powinna być pierwsza, a z zakresem (`>`, `BETWEEN`) druga!

### Indeks częściowy (Partial Index) i Pokrywający (Covering)
* **Partial Index:** `CREATE INDEX idx_failed_orders ON orders(created_at) WHERE status = 'FAILED';` — zajmuje ułamek miejsca i nie spowalnia zapisu innych statusów, jeśli błędnych jest tylko 1%.
* **Covering Index (`INCLUDE`):** zawiera w samym indeksie również kolumny z `SELECT`, umożliwiając ultraszybki **`Index Only Scan`** (bez zaglądania do głównej tabeli).

---

## 2. Kiedy indeks szkodzi?

1. Każdy `INSERT`, `UPDATE`, `DELETE` musi zaktualizować wszystkie indeksy na tabeli (wolniejszy zapis).
2. Mała tabela (kilkaset wierszy) albo niska selektywność (np. `boolean` 50/50) — planer słusznie wybierze `Seq Scan`.

---

## 3. Jak czytać `EXPLAIN ANALYZE`?

* `Seq Scan` — pełny skan tabeli (czerwona flaga na dużej tabeli przy szukaniu pojedynczych rekordów).
* `Index Scan` — zejście po indeksie + doczytanie wierszy z tabeli (*heap fetches*).
* `Bitmap Index Scan` — przydatne przy łączeniu kilku indeksów (`AND` / `OR`) lub większej liczbie pasujących wierszy.
* Zwracaj uwagę na różnicę `rows=...` (szacunek planera) vs `actual rows=...` (rzeczywistość — duża rozbieżność sugeruje przestarzałe statystyki i potrzebę `ANALYZE`).
