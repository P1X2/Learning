---
title: Quiz interaktywny — Kotlin, Coroutines i Reaktywność
topic: computer-science
tags:
  - quiz
  - kotlin
  - coroutines
  - reactive
updated: 2026-12-30
---

# Quiz: Kotlin, Coroutines i Imperatywne vs Reaktywne

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj interaktywny quiz HTML (`Generative UI` — radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte **po jednym**, czekaj na odpowiedź, oceń i pogłęb jeśli trzeba.

---

## Bank pytań (6 pytań)

1. **[Kotlin Interop]** Czym jest *platform type* (`String!`) przy wywołaniu kodu Javy z Kotlina i jak uniknąć związanego z nim `NullPointerException`?
   * *Kryteria:* brak adnotacji `@Nullable/@NotNull` po stronie Javy; bezpieczne przypisanie do typu nullowalnego `String?` i obsługa `?:` / `?.`.
2. **[inline / reified]** Po co w Kotlinie stosuje się `inline fun <reified T>`? Podaj typowe zastosowanie w backendzie.
   * *Kryteria:* obejście *type erasure* na JVM (wklejenie ciała funkcji w miejsce wywołania daje dostęp do `T::class.java`, np. deserializacja JSON).
3. **[Coroutines pod spodem]** Czy funkcja `suspend` blokuje wątek? Jak kompilator Kotlina realizuje `suspend` pod spodem?
   * *Kryteria:* nie blokuje, zawiesza wykonanie i zwalnia wątek; kompilator zamienia ją na maszynę stanów + ukryty parametr `Continuation` (CPS).
4. **[Structured Concurrency]** Porównaj `coroutineScope` i `supervisorScope`, gdy jedno z równoległych zadań `async` rzuci wyjątek.
   * *Kryteria:* `coroutineScope` anuluje pozostałe dzieci i rzuca błąd wyżej; `supervisorScope` izoluje błąd dziecka i nie anuluje rodzeństwa.
5. **[Flow vs Channel]** Kiedy użyjesz `Flow`, a kiedy `Channel`? Co oznacza, że `Flow` jest *cold*?
   * *Kryteria:* `Flow` to *cold stream* (startuje dopiero na `.collect()`, ma backpressure); `Channel` to *hot* kolejka między korutynami (1 element -> 1 odbiorca).
6. **[WebFlux vs Virtual Threads / MVC]** Dlaczego blokujące JDBC wewnątrz Spring WebFlux zabija wydajność serwera, i kiedy dziś wybrałbyś MVC + Virtual Threads zamiast WebFluxa?
   * *Kryteria:* WebFlux ma mały Event Loop (Netty ~liczba rdzeni CPU) — blokowanie wątku zatrzymuje cały serwer; MVC + Virtual Threads / Coroutines wybieramy, gdy chcemy prostego kodu imperatywnego i JDBC bez potrzeby pełnego streamingu/backpressure.
