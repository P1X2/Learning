---
title: Quiz interaktywny — Sieci, DNS, HTTP/TLS, CORS i gRPC
topic: computer-science
tags:
  - quiz
  - networking
  - dns
  - http
  - tls
updated: 2026-12-30
---

# Quiz: Sieci, DNS, HTTP, TLS, Load Balancing

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj interaktywny quiz HTML (`Generative UI` — radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte **po jednym**, czekaj na odpowiedź użytkownika i oceń ją wg kryteriów.

---

## Bank pytań (7 pytań)

1. **[Podróż requestu]** Wpisujesz w przeglądarce `https://api.firma.pl/orders`. Wymień po kolei główne etapy sieciowe, zanim Spring Boot dostanie zapytanie.
   * *Kryteria:* DNS (rekord A/AAAA/CNAME) → TCP 3-way handshake → TLS handshake → zapytanie HTTP → Reverse Proxy / Load Balancer (TLS termination) → serwer aplikacji.
2. **[TCP vs UDP]** Czym różni się TCP od UDP i dlaczego HTTP/3 przeszedł z TCP na QUIC (nad UDP)?
   * *Kryteria:* TCP = połączeniowy, ACK, kolejność, retransmisje; UDP = bezpołączeniowy, brak gwarancji, niskie opóźnienia; HTTP/3 (QUIC) eliminuje *Head-of-Line Blocking* na warstwie transportowej i przyspiesza nawiązywanie połączenia.
3. **[Rekordy DNS]** Jaka jest różnica między rekordami DNS typu `A`, `CNAME`, `MX` i `TXT`?
   * *Kryteria:* `A` → IPv4; `CNAME` → alias na inną nazwę domenową; `MX` → poczta; `TXT` → weryfikacja domeny / SPF/DKIM.
4. **[HTTP Idempotentność]** Dlaczego ponowienie `PUT` po błędzie sieciowym jest bezpieczne, a ponowienie `POST` może zdublować płatność? Jak zabezpieczamy `POST`?
   * *Kryteria:* `PUT` jest idempotentny (zastępuje zasób tym samym stanem), `POST` nie jest; przy `POST` stosujemy nagłówek `Idempotency-Key` weryfikowany po stronie serwera.
5. **[HTTPS / TLS]** Dlaczego w HTTPS używa się **zarówno** szyfrowania asymetrycznego, jak i symetrycznego?
   * *Kryteria:* asymetryczne jest za wolne dla całego ruchu → służy tylko podczas *TLS Handshake* (weryfikacja certyfikatu CA + uzgodnienie klucza sesyjnego), a właściwe dane lecą szybkim szyfrowaniem symetrycznym (AES).
6. **[Kody HTTP & LB]** Użytkownik dostaje `504 Gateway Timeout` zamiast `500`. Co to oznacza? A czym różni się Load Balancer L4 od L7?
   * *Kryteria:* `504` = proxy/LB nie doczekało się odpowiedzi z backendu przed swoim timeoutem; L4 balansuje po IP/porcie (TCP), L7 rozumie HTTP (ścieżki, nagłówki).
7. **[CORS]** Dlaczego zapytanie działa z `curl`a/Postmana, a przeglądarka je blokuje błędem CORS?
   * *Kryteria:* CORS egzekwuje **przeglądarka** (Same-Origin Policy) przy różnych originach, sprawdzając `Access-Control-Allow-Origin` (a dla żądań *non-simple*, np. `application/json` lub z nagłówkiem `Authorization`, wysyłając najpierw preflight `OPTIONS`).
