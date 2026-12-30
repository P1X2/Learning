---
title: Kotlin Coroutines, Structured Concurrency i Flow
topic: computer-science
tags:
  - kotlin
  - coroutines
  - flow
  - structured-concurrency
updated: 2026-12-30
---

# Kotlin Coroutines, Structured Concurrency i `Flow`

---

## 1. Jak działa `suspend` pod spodem?

* Funkcja `suspend` **nie blokuje wątku** — może zostać zawieszona w punkcie zawieszenia (czekając na I/O) i wznowiona po otrzymaniu odpowiedzi.
* **CPS (Continuation Passing Style) + State Machine:** kompilator Kotlina dopisuje ukryty parametr `Continuation<T>` i zamienia funkcję w maszynę stanów (`label = 0, 1, 2...`), zapisując zmienne lokalne między zawieszeniami. Dzięki temu piszesz czytelny kod sekwencyjny bez callback hell!

---

## 2. Structured Concurrency

* Nigdy nie używaj `GlobalScope.launch` na produkcji (tworzy niekontrolowane korutyny, ryzyko wycieków i gubienia wyjątków).
* Każda korutyna działa w **`CoroutineScope`**:
  * Rodzic czeka, aż wszystkie dzieci zakończą pracę.
  * Anulowanie rodzica anuluje dzieci (**cooperative cancellation** — korutyna musi sprawdzać punkty zawieszenia / `isActive`, nie ignoruj `CancellationException` w szerokim `catch (e: Exception)`!).
* **`coroutineScope` vs `supervisorScope`:**
  * `coroutineScope`: błąd jednego dziecka natychmiast anuluje resztę rodzeństwa i wyrzuca wyjątek w górę.
  * `supervisorScope`: błąd jednego dziecka **nie anuluje** pozostałych (każde obsługuje swój błąd niezależnie).

---

## 3. Dispatchers i Strumienie (`Flow` vs `Channel`)

| Element | Rola |
| :--- | :--- |
| `Dispatchers.Default` | Zadania **CPU-bound** (pula ~liczby rdzeni CPU) |
| `Dispatchers.IO` | Blokujące **I/O** (JDBC, dysk — elastyczna pula, domyślnie do 64 wątków) |
| `Flow<T>` | **Cold stream** (leniwy — startuje dopiero przy `.collect()`), ma wbudowany **backpressure** |
| `Channel<T>` | **Hot** kolejka między korutynami (1 wysłany element odbiera 1 odbiorca) |
| `StateFlow` / `SharedFlow` | **Hot** strumienie rozgłaszające (wiele subskrybentów widzi ten sam strumień) |
