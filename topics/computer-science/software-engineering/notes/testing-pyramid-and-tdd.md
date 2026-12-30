---
title: Piramida testów, Test Doubles (Mock/Stub/Fake) i TDD
topic: computer-science
tags:
  - testing
  - testcontainers
  - tdd
  - junit
updated: 2026-12-30
---

# Piramida testów, Test Doubles i TDD

---

## 1. Piramida testów w nowoczesnym backendzie

1. **Podstawa (~70%) — Testy jednostkowe (Unit Tests):**
   * Testują logikę biznesową, walidacje i przypadki brzegowe w izolacji (bez Springa, bez Dockera).
   * Szybkie (milisekundy), deterministyczne. Narzędzia: JUnit 5, AssertJ / Kotest, Mockito / MockK.
2. **Środek (~20%) — Testy integracyjne i warstwowe (Slice & Testcontainers):**
   * `@WebMvcTest` (serializacja JSON, walidacja `@Valid`, kody HTTP, filtry Security).
   * Pełne testy z **Testcontainers** (prawdziwy PostgreSQL, Kafka, Redis w Dockerze) — sprawdzają migracje Flyway, prawdziwe zapytania SQL/indeksy oraz serializację na Kafce.
3. **Szczyt (~10%) — Testy End-to-End (E2E) / Kontraktowe:**
   * Najwolniejsze i najbardziej kruche; weryfikują krytyczne ścieżki całego systemu lub kontrakty między serwisami.

---

## 2. Test Doubles: Dummy, Stub, Mock, Spy i Fake (pytanie na rozmowach!)

| Typ | Co robi? | Kiedy używać? |
| :--- | :--- | :--- |
| **Dummy** | Pusty obiekt przekazywany tylko po to, by skompilował się podpis metody | Gdy parametr jest wymagany, ale nieużywany w teście |
| **Stub** | Zwraca **zahardkodowane dane** na zadane wywołanie (`when(repo.find(1)).thenReturn(user)`) | Gdy interesuje Cię **stan / wynik** zwracany przez testowaną klasę |
| **Mock** | Dodatkowo **weryfikuje interakcje** (`verify(notifier, times(1)).send(...)`) | Gdy skutkiem ubocznym jest np. wysłanie maila / zdarzenia i chcesz sprawdzić, że zostało wywołane dokładnie raz |
| **Spy** | Opakowuje **prawdziwy obiekt** — domyślnie wykonuje realne metody, ale rejestruje wywołania i pozwala nadpisać wybrane (`Mockito.spy` / `spyk` w MockK) | Gdy chcesz zweryfikować wywołanie na realnej implementacji lub podmienić tylko 1 metodę (stosuj ostrożnie!) |
| **Fake** | Działająca, uproszczona implementacja (np. `InMemoryOrderRepository` oparty na `ConcurrentHashMap`) | **Bardzo niedoceniane i świetne!** Mniej kruche niż setki `when(...).thenReturn(...)` przy refaktoryzacji |

---

## 3. TDD (Test-Driven Development) — cykl Red–Green–Refactor

1. **Red:** piszesz test dla nowej funkcjonalności — test nie przechodzi (albo nie kompiluje się).
2. **Green:** piszesz najprostszy możliwy kod, żeby test zaświecił na zielono.
3. **Refactor:** czyścisz kod (SOLID, nazewnictwo, duplikacja) mając pewność, że testy chronią przed regresją.
