# Zadanie 03: Pułapki `@Transactional` i Spring AOP

**Dziedzina:** Spring Boot & JPA  
**Język:** Java 21 lub Kotlin

---

## Treść
W małym projekcie Spring Boot + PostgreSQL (Testcontainers) przetestuj na własnej skórze dwa klasyczne bugi produkcyjne:

1. **Self-invocation:** napisz serwis `AccountService`, w którym metoda `outerMethod()` zapisuje rekord `A` (z `@Transactional`), a następnie woła `this.auditMethod()` oznaczoną `@Transactional(propagation = Propagation.REQUIRES_NEW)` zapisującą rekord `B`, po czym `outerMethod()` rzuca `RuntimeException`.
   * Sprawdź w teście, że rekord `B` **również zniknął** (bo `this.` ominęło Proxy AOP!).
   * Napraw to wydzielając `AuditService` jako osobny bean i potwierdź testem, że `B` przetrwał rollback `A`.
2. **Checked Exception:** dodaj metodę `@Transactional` rzucającą `IOException` (bez `rollbackFor`) i potwierdź testem, że Spring zrobił **COMMIT** zamiast rollbacku; następnie napraw przez `rollbackFor = Exception.class`.
