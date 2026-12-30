---
title: MongoDB — baza dokumentowa (Embedding vs Referencing)
topic: computer-science
tags:
  - nosql
  - mongodb
  - databases
updated: 2026-12-30
---

# MongoDB — Baza Dokumentowa

---

## 1. Model dokumentowy (BSON)

* Dane trzymane są w **kolekcjach** jako dokumenty **BSON** (binarny JSON) o maksymalnym rozmiarze **16 MB** na dokument.
* Brak sztywnych migracji kolumn dla całej tabeli (*schema-flexible*), choć na produkcji warto wymuszać walidację schematu JSON Schema lub walidację w kodzie aplikacji.
* Posiada indeksy B-Tree (pojedyncze, złożone, na polach tablicowych *multikey*, tekstowe, TTL do automatycznego wygaszania dokumentów).

---

## 2. Kluczowa decyzja: Osadzać (Embedding) czy Referencjonować?

| Strategia | Kiedy stosować? | Zalety / Ryzyka |
| :--- | :--- | :--- |
| **Osadzanie (Embedded)** | Dane czytane razem (np. pozycje zamówienia w `Order`, adresy użytkownika), mała i **ograniczona** liczba elementów (1-do-kilku) | 1 szybki odczyt bez `$lookup`; **ryzyko:** przekroczenie limitu 16 MB lub częste dopisywanie do wielkiej tablicy |
| **Referencje (`ObjectId`)** | Nieograniczona liczba dzieci (np. miliony zdarzeń/komentarzy), dane współdzielone (M:N) albo często aktualizowane niezależnie | Brak puchnięcia dokumentu rodzica; **koszt:** potrzeba osobnych zapytań lub kosztownego `$lookup` |

---

## 3. Transakcje i kiedy NIE wybierać MongoDB

* Od wersji 4.0 MongoDB wspiera transakcje ACID na wielu dokumentach (w Replica Set), ale z wyższym narzutem niż PostgreSQL.
* **Nie wybieraj MongoDB**, jeśli Twoja domena to gęsta sieć relacji z wieloma `JOIN`ami i rygorystycznymi transakcjami finansowymi — tam **PostgreSQL** (z typem `JSONB` dla pojedynczych elastycznych pól!) będzie prostszy i bezpieczniejszy.
* **Wybieraj MongoDB**, gdy budujesz katalogi produktów z różnymi atrybutami, CMS, profile, agregaty domenowe czytane i zapisywane jako całość.
