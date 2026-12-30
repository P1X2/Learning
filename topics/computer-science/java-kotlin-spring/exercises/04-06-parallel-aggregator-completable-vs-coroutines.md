# Zadanie 04-06: Równoległy agregator (`CompletableFuture` vs `supervisorScope`)

**Dziedzina:** Asynchroniczność i Timeouty  
**Język:** Java 21 lub Kotlin

---

## Treść
Zasymuluj metodę `getUserDashboard(userId)` pobierającą dane z 3 niezależnych serwisów (każdy symuluje opóźnienie I/O):
1. `ProfileService` (wymagany, 150 ms) — jeśli padnie, całość powinna rzucić wyjątek.
2. `OrdersService` (opcjonalny, 180 ms) — może rzucić wyjątek; wtedy zwracamy pustą listę zamówień jako fallback.
3. `LoyaltyService` (opcjonalny, czasem wisi 2000 ms) — jeśli nie odpowie w **300 ms**, zwracamy `null` (brak punktów) zamiast zawiesić cały dashboard.

## Wymagania
* Całe `getUserDashboard` przy zdrowych serwisach musi wykonać się w **< 250 ms** (równolegle, a nie `150 + 180 + ...`!).
* W Javie użyj `CompletableFuture` z własnym `ExecutorService` + `orTimeout` + `exceptionally`.
* W Kotlinie porównaj w testach zachowanie `coroutineScope` vs `supervisorScope` + `withTimeoutOrNull`.
