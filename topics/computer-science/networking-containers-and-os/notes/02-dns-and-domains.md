---
title: DNS i Domeny — jak działa rozwiązywanie nazw i główne rekordy
topic: computer-science
tags:
  - networking
  - dns
  - domains
updated: 2026-12-30
---

# DNS i Domeny

**DNS (Domain Name System)** tłumaczy nazwy domenowe (`api.firma.pl`) na adresy IP zrozumiałe dla routerów.

---

## 1. Jak działa zapytanie DNS?

1. Przeglądarka i system sprawdzają lokalny cache oraz plik `/etc/hosts`.
2. Jeśli brak → zapytanie trafia do **DNS Resolvera** (np. dostawcy internetu albo `8.8.8.8` / `1.1.1.1`).
3. Jeśli Resolver nie ma wpisu w cache, odpytuje hierarchicznie:
   * **Root Server (`.`):** odsyła do serwera TLD (`.pl` / `.com`).
   * **TLD Server:** odsyła do autorytatywnych serwerów nazw domeny `firma.pl` (`NS`).
   * **Authoritative Nameserver:** zwraca końcowe IP.
4. Wynik jest zapisywany w cache na czas określony przez **TTL** (*Time To Live*, np. `300s`).

---

## 2. Najważniejsze rekordy DNS

| Rekord | Znaczenie | Przykład |
| :--- | :--- | :--- |
| **`A`** | Mapuje nazwę na adres **IPv4** | `api.firma.pl -> 34.117.10.5` |
| **`AAAA`** | Mapuje nazwę na adres **IPv6** | `api.firma.pl -> 2606:4700:...` |
| **`CNAME`** | Alias domeny na **inną nazwę domenową** (często wskazuje Load Balancer w chmurze; nie stosuje się na samym korzeniu `firma.pl`) | `www.firma.pl -> lb.eu-central.elb.amazonaws.com` |
| **`MX`** | Serwery pocztowe obsługujące maile dla domeny | `10 mail.firma.pl` |
| **`TXT`** | Dowolny ciąg tekstowy — weryfikacja własności domeny (Google/AWS) i zabezpieczenia poczty (SPF, DKIM, DMARC) | `"v=spf1 include:..."` |
| **`NS`** | Wskazuje autorytatywne serwery nazw zarządzające strefą DNS tej domeny | `ns1.cloudflare.com` |
