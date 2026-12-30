# Zadanie 03: Klient HTTP z jawnymi timeoutami w Javie / Kotlinie

**Dziedzina:** Sieci w kodzie aplikacji  
**Język:** Java 21 lub Kotlin

---

## Treść
Użyj standardowego `java.net.http.HttpClient` i przetestuj na własnej skórze dwa różne rodzaje błędów sieciowych (np. przeciwko lokalnemu `ServerSocket` lub WireMockowi).

## Wymagania
1. Ustaw jawnie `connectTimeout = 1s` i `requestTimeout = 2s`.
2. Zasymuluj przypadek A: połączenie z zamkniętym portem (`ConnectException` — `Connection refused`).
3. Zasymuluj przypadek B: lokalny serwer `ServerSocket` akceptuje połączenie TCP, ale nic nie odsyła przez 5 sekund → klient musi przerwać po 2 sekundach z `HttpTimeoutException` (read timeout).
4. Dodaj prosty test pokazujący, jak brak `requestTimeout` zawiesiłby wątek w nieskończoność!
