# Zadanie 04: Thread-safe Rate Limiter

**Dziedzina:** Java / Kotlin Concurrency  
**Język:** Java 21 lub Kotlin

---

## Treść
Zaimplementuj klasę `RateLimiter(maxRequests: Int, window: Duration)` z metodą `allowRequest(userId: String): Boolean`, która w bezpieczny wątkowo sposób zezwala na maksymalnie `maxRequests` zapytań w przesuwnym lub stałym oknie `window`.

## Wymagania techniczne
1. **Wariant Java:** użyj `ConcurrentHashMap` + synchronizacji per użytkownik: struktura okna (np. kolejka timestampów `Deque<Instant>` lub licznik) chroniona per-user `ReentrantLock` / `synchronized` (albo atomowa aktualizacja w `ConcurrentHashMap.compute(userId, ...)` — uwaga: samo `ArrayDeque` **nie** jest thread-safe!). **Nie** blokuj całej mapy dla wszystkich użytkowników jednym globalnym lockiem!
2. **Wariant Kotlin:** zaimplementuj wersję korutynową z `Mutex` z `kotlinx.coroutines.sync` (bez blokowania wątku!).
3. **Testy:** uruchom 50 równoległych wątków (`ExecutorService` + `CountDownLatch`) lub 50 korutyn (`coroutineScope`) uderzających dla jednego `userId` i potwierdź asercją, że przeszło dokładnie `maxRequests` żądań.
