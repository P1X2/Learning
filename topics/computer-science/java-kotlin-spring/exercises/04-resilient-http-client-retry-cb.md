# Zadanie 04: Odporny klient HTTP (Timeouty, Retry, Circuit Breaker)

**Dziedzina:** Spring Boot & Resilience4j  
**Język:** Java 21 lub Kotlin

---

## Treść
Skonfiguruj klienta HTTP (`RestClient` lub `WebClient`) rozmawiającego z lokalnym WireMockiem / MockWebServerem.

## Wymagania
1. Ustaw jawnie `connectTimeout = 1s` i `readTimeout = 2s`.
2. Skonfiguruj **Retry** (Resilience4j): max 3 próby z exponential backoff, **wyłącznie** dla błędów `5xx` i timeoutów — ignoruj i nie ponawiaj `400 Bad Request` / `404 Not Found`!
3. Dodaj **Circuit Breaker** i napisz test integracyjny, w którym po 5 kolejnych błędach `503` obwód otwiera się (`OPEN`) i kolejne wywołanie natychmiast zwraca fallback bez uderzania w WireMock.
