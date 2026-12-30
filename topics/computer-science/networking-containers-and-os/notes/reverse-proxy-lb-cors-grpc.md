---
title: Reverse Proxy, Load Balancer (L4 vs L7), CORS i REST vs gRPC
topic: computer-science
tags:
  - networking
  - load-balancer
  - cors
  - grpc
updated: 2026-12-30
---

# Reverse Proxy, Load Balancing, CORS i REST vs gRPC

---

## 1. Reverse Proxy i Load Balancer (L4 vs L7)

* **Forward Proxy** stoi po stronie klienta (np. VPN/proxy firmowe ukrywające klienta). **Reverse Proxy** (Nginx, Envoy, AWS ALB) stoi przed serwerami backendowymi — robi **TLS Termination**, routing, rate limiting i balansuje ruch.
* **L4 Load Balancer (Warstwa Transportowa):** kieruje pakiety wyłącznie po **IP i porcie** (TCP/UDP) — ekstremalnie szybki, nie rozpakowuje HTTPS.
* **L7 Load Balancer (Warstwa Aplikacji):** rozumie **HTTP** — może kierować `/api/orders` do jednego serwisu, a `/api/users` do drugiego, sprawdzać nagłówki i ciasteczka.

---

## 2. CORS (Cross-Origin Resource Sharing)

* **Częste nieporozumienie:** CORS to zabezpieczenie **przeglądarki** (Polityka Same-Origin), a nie serwera! Dlatego w Postmanie lub `curl`u API działa, a na froncie wybucha.
* Jeśli frontend z `https://app.pl` wysyła request na inny *origin* (`https://api.pl` lub inny port `localhost:3000` → `localhost:8080`), przeglądarka wysyła najpierw zapytanie **`OPTIONS` (preflight)** i wymaga od backendu nagłówka `Access-Control-Allow-Origin`.

---

## 3. REST (JSON) vs gRPC (Protobuf)

| Kryterium | REST (JSON / HTTP 1.1) | gRPC (Protobuf / HTTP 2) |
| :--- | :--- | :--- |
| **Format** | Tekstowy JSON (czytelny dla człowieka) | Binarny Protobuf (mniejszy, szybsza serializacja) |
| **Kontrakt** | OpenAPI / Swagger (opcjonalny) | Ścisły plik `.proto` + automatyczne generowanie klientów |
| **Wsparcie w przeglądarce** | Natywne | Wymaga proxy (gRPC-Web) |
| **Gdzie stosować?** | Publiczne API, komunikacja z frontendem | Szybka wewnętrzna komunikacja **mikroserwis ↔ mikroserwis** i streaming |
