# Zadanie 04: Cache-Aside w Java / Kotlin + Redis

**Dziedzina:** Bazy Danych (Redis + SQL)  
**Język:** Java 21 lub Kotlin

---

## Treść
Zaimplementuj klasę `ProductService(productRepository, redisClient)` według wzorca **Cache-Aside**.

## Wymagania
1. `getProduct(id)`: najpierw sprawdza Redisa (`product:{id}`); przy *Cache Miss* czyta z repozytorium SQL, zapisuje do Redisa z `TTL = 60s` i zwraca wynik.
2. `updateProductPrice(id, newPrice)`: aktualizuje cenę w bazie SQL i **usuwa klucz** w Redisie (`DEL`).
3. **Ochrona przed Cache Penetration:** jeśli produktu nie ma nawet w bazie, zapisz krótkotrwały marker braku (np. 10s), żeby boty nie bombardowały bazy ciągłym pytaniem o nieistniejące ID.
4. Napisz test integracyjny (Testcontainers Redis + Postgres lub stub repozytorium) weryfikujący: pierwsze wywołanie uderza w DB, drugie czyta z Redisa (`verify(repo, times(1))`), a po `update` trzecie znów odświeża z DB.
