---
title: Redis — magazyn in-memory, struktury danych i wzorce cache
topic: computer-science
tags:
  - redis
  - caching
  - nosql
updated: 2026-12-30
---

# Redis — Magazyn In-Memory

Redis przechowuje dane w pamięci RAM, osiągając opóźnienia poniżej **1 milisekundy**. Jest jednowątkowy w warstwie wykonywania komend (dzięki czemu pojedyncze komendy i skrypty Lua są atomowe bez ciężkich locków!).

---

## 1. Najważniejsze struktury danych w Redisie

* **`String`:** cache prostych obiektów JSON, liczniki atomowe (`INCR`), flagi z `EX` (TTL).
* **`Hash`:** słownik pól (np. przechowuj obiekt użytkownika bez serializowania całego JSONa przy zmianie jednego pola).
* **`Set`:** unikalne zbiory (np. tagi, aktywni użytkownicy).
* **`Sorted Set (ZSET)`:** elementy posortowane po wadze (`score`) — **idealne** do rankingów/leaderboardów oraz precyzyjnego **Sliding Window Rate Limitera** (score = timestamp)!

---

## 2. Wzorce użycia i pułapki produkcyjne

1. **Cache-Aside (Lazy Loading):**
   * Odczyt: sprawdź Redis → *Cache Miss* → czytaj z DB → zapisz do Redisa z **TTL** → zwróć.
   * Zapis/aktualizacja: zaktualizuj DB i **usuń (`DEL`)** wpis w Redisie (bezpieczniejsze niż nadpisywanie przy współbieżnych wątkach!).
2. **Cache Stampede (Thundering Herd):** wygasa gorący klucz TTL i setki zapytań naraz uderzają w Postgresa. Ochrona: losowy *jitter* dodany do TTL, odświeżanie asynchroniczne przed wygaśnięciem lub *singleflight* (tylko 1 wątek pyta DB).
3. **Cache Penetration:** atak zapytaniami o nieistniejące ID (za każdym razem *Cache Miss* idzie do DB). Ochrona: cache'owanie pustych wyników (`NULL` z krótkim TTL) lub **Bloom Filter**.
4. **Eviction Policy:** gdy zabraknie pamięci (`maxmemory`), dla cache'u ustawia się `allkeys-lru` (wyrzuca najdawniej używane), a gdy trzymasz tam ważne kolejki/stan — `noeviction`.
