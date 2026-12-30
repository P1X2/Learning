---
title: Podstawy sieci — IP, Porty, TCP (3-way handshake) vs UDP
topic: computer-science
tags:
  - networking
  - tcp
  - udp
  - ip
updated: 2026-12-30
---

# Podstawy sieci: IP, Porty, TCP vs UDP

---

## 1. Adresy IP i Porty

* **IPv4 vs IPv6:** `IPv4` to 32 bity (np. `192.168.1.10`), `IPv6` to 128 bitów.
* **Adresy specjalne, które musisz rozumieć:**
  * `127.0.0.1` (`localhost`) — pętla zwrotna (*loopback*), ruch nie opuszcza maszyny (w kontenerze Dockera `localhost` oznacza **sam kontener**!).
  * `0.0.0.0` przy starcie serwera — „nasłuchuj na wszystkich interfejsach sieciowych tej maszyny” (dlatego aplikacje w Dockerze muszą bindować się na `0.0.0.0:8080`, a nie na `127.0.0.1`).
  * Zakresy prywatne (np. `10.0.0.0/8`, `192.168.0.0/16`) — używane wewnątrz biur, chmurowych VPC i sieci Docker.
* **Port (0–65535):** identyfikator procesu na maszynie (`80` HTTP, `443` HTTPS, `5432` PostgreSQL, `6379` Redis, `8080` Spring Boot).

---

## 2. TCP vs UDP

| Cecha | **TCP** (Transmission Control Protocol) | **UDP** (User Datagram Protocol) |
| :--- | :--- | :--- |
| **Połączenie** | Połączeniowy — zaczyna od **3-way handshake** (`SYN` → `SYN-ACK` → `ACK`) | Bezpołączeniowy („wyślij i zapomnij”) |
| **Niezawodność** | Gwarantuje dostarczenie wszystkich bajtów we **właściwej kolejności** (ACK + retransmisje) | Brak gwarancji dostarczenia i kolejności |
| **Narzut / Opóźnienie** | Wyższe (handshake, kontrola przepływu i przeciążeń) | Minimalne |
| **Zastosowania** | HTTP/1.1, HTTP/2, REST, gRPC, PostgreSQL, Redis, Kafka | DNS (tradycyjnie), streaming wideo/VoIP, gry, **HTTP/3 (QUIC)** |
