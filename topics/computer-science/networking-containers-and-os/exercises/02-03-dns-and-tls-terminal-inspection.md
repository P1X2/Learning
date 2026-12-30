# Zadanie 02-03: Diagnostyka DNS i TLS w terminalu

**Dziedzina:** Sieci, DNS i HTTP

---

## Kroki do wykonania na Macu
1. Odpytaj DNS o różne rekordy:
   * `dig A github.com` (adresy IPv4 + czas TTL)
   * `dig AAAA google.com` (adresy IPv6 — `github.com` nie publikuje rekordów AAAA!)
   * `dig MX gmail.com` (serwery pocztowe)
   * `dig TXT google.com` (rekordy SPF/weryfikacyjne)
2. Wykonaj `curl -v https://api.github.com/zen` i wskaż w logu:
   * etap rozwiązania DNS i połączenia TCP,
   * etap **TLS Handshake** (wynegocjowana wersja TLS 1.3 i certyfikat),
   * protokół (`HTTP/2`), nagłówki odpowiedzi i kod `200`.
3. Sprawdź, co się stanie przy próbie `curl -v http://api.github.com/zen` (przekierowanie `301`).
