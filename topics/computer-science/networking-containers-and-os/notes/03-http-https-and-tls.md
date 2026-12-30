---
title: HTTP, kody statusu, idempotentność oraz HTTPS / TLS Handshake
topic: computer-science
tags:
  - http
  - https
  - tls
  - rest
updated: 2026-12-30
---

# HTTP, Kody Statusu i HTTPS / TLS

---

## 1. Metody HTTP i Idempotentność

* **Bezpieczne (Safe):** nie zmieniają stanu na serwerze (`GET`, `HEAD`, `OPTIONS`).
* **Idempotentne:** powtórzenie tego samego żądania 5 razy daje ten sam stan serwera co wykonanie go 1 raz:
  * **Idempotentne:** `GET`, `PUT` (nadpisanie całego zasobu), `DELETE`.
  * **NIE-idempotentne:** `POST` (tworzy nowy zasób / płatność — dlatego przy krytycznym `POST` stosujemy nagłówek `Idempotency-Key`!).

---

## 2. Najważniejsze kody statusu HTTP

* `200 OK`, `201 Created`, `204 No Content`.
* `301 Moved Permanently` (cache'owane!) vs `302` / `307` (tymczasowe).
* `400 Bad Request` (błąd walidacji), **`401 Unauthorized`** (brak poprawnego uwierzytelnienia), **`403 Forbidden`** (zalogowany, brak uprawnień), `404 Not Found`, `409 Conflict` (np. konflikt wersji / duplikat), `429 Too Many Requests` (rate limit).
* `500 Internal Server Error`, **`502 Bad Gateway`** (backend padł lub zwrócił śmieci do proxy), **`503 Service Unavailable`**, **`504 Gateway Timeout`** (backend odpowiadał za wolno dla Load Balancera).

---

## 3. Ewolucja HTTP (1.1 vs 2 vs 3)

* **HTTP/1.1:** tekstowy, jedno zapytanie naraz per połączenie TCP (*Head-of-Line Blocking* w HTTP).
* **HTTP/2:** binarny, **multipleksowanie** wielu równoległych żądań na jednym połączeniu TCP, kompresja nagłówków — wymagany przez **gRPC**.
* **HTTP/3:** działa nad **QUIC (UDP)** — eliminuje Head-of-Line Blocking nawet na warstwie transportowej i przyspiesza handshake na niestabilnych sieciach mobilnych.

---

## 4. HTTPS i TLS Handshake

* **Cel TLS:** poufność (szyfrowanie), integralność, uwierzytelnienie serwera (certyfikat X.509 podpisany przez **CA**, np. Let's Encrypt).
* **Dlaczego oba rodzaje szyfrowania?** Kryptografia **asymetryczna** (klucz publiczny/prywatny) jest za wolna do przesyłania całych payloadów. Podczas **TLS Handshake** używa się jej tylko do weryfikacji certyfikatu i bezpiecznego uzgodnienia wspólnego **klucza sesyjnego**, po czym cały ruch leci szybkim szyfrowaniem **symetrycznym** (np. AES-GCM).
* **mTLS (Mutual TLS):** obie strony (klient i serwer) wymieniają się i sprawdzają certyfikaty — częste w komunikacji **serwis ↔ serwis**.
