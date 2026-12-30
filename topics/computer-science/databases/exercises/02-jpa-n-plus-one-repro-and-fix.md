# Zadanie 02: Reprodukcja i naprawa problemu N+1 w JPA

**Dziedzina:** Bazy Danych (JPA / Hibernate)  
**Język:** Java 21 lub Kotlin

---

## Treść
W projekcie Spring Boot + Testcontainers (PostgreSQL) zamodeluj relację `Author (1) -> (*) Book` z domyślnym `FetchType.LAZY`.

## Wymagania
1. Zapisz w teście 10 autorów, z których każdy ma po 5 książek.
2. Włącz zliczanie zapytań SQL (np. logi Hibernate `generate_statistics=true` albo `datasource-proxy`).
3. Pobierz wszystkich autorów (`authorRepository.findAll()`) i przeczytaj tytuły ich książek — udowodnij w teście, że wykonało się `11` zapytań (N+1).
4. Napraw na dwa sposoby i potwierdź spadek do `1` zapytania:
   * przez `@EntityGraph` / `JOIN FETCH`,
   * przez projekcję bezpośrednio do DTO.
5. Dodaj test pokazujący ostrzeżenie `HHH90003004` przy próbie połączenia `JOIN FETCH` z `Pageable`.
