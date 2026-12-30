---
title: Quiz interaktywny — Wnętrzności Spring Boot, AOP i Security
topic: computer-science
tags:
  - quiz
  - spring-boot
  - aop
  - spring-security
updated: 2026-12-30
---

# Quiz: Spring Boot, AOP, Transakcje i Security

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj interaktywny quiz HTML (`Generative UI` — radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte **po jednym**, czekaj na odpowiedź i oceń ją szczegółowo.

---

## Bank pytań (6 pytań)

1. **[DI & Stanowość]** Dlaczego wstrzykiwanie przez konstruktor wygrywa z `@Autowired` na polu, i dlaczego beany o domyślnym scope `singleton` nie mogą trzymać danych per-request w swoich polach?
   * *Kryteria:* niemutowalność (`final`/`val`), łatwe testy bez Springa, jawność zależności; singleton jest współdzielony między wszystkimi wątkami HTTP → race conditions.
2. **[AOP Self-Invocation]** Metoda `a()` bez adnotacji wywołuje `this.b()`, gdzie `b()` ma `@Transactional`. Czy transakcja powstanie? Dlaczego i jak to naprawić?
   * *Kryteria:* nie — wywołanie `this.` omija obiekt Proxy (CGLIB/JDK); naprawa przez wydzielenie `b()` do osobnego beana.
3. **[Rollback na wyjątkach]** Co zrobi Spring, jeśli w metodzie `@Transactional` poleci `IOException` (wyjątek *checked*)?
   * *Kryteria:* zatwierdzi transakcję (COMMIT)! Domyślny rollback jest tylko dla `RuntimeException` i `Error` — trzeba dodać `rollbackFor = Exception.class`.
4. **[HikariCP & REQUIRES_NEW]** Jak nadużywanie `Propagation.REQUIRES_NEW` lub wywołań REST wewnątrz `@Transactional` może zablokować aplikację?
   * *Kryteria:* trzymanie otwartego połączenia DB podczas I/O sieciowego albo blokowanie 2 połączeń naraz przez jeden wątek → wyczerpanie puli HikariCP / deadlock puli.
5. **[Spring Security]** Jaka jest różnica między kodem `401 Unauthorized` a `403 Forbidden`, i na czym polega bezstanowe uwierzytelnianie JWT?
   * *Kryteria:* 401 = brak/niepoprawna tożsamość (Authentication); 403 = zalogowany, ale brak roli/uprawnień (Authorization); JWT weryfikowane podpisem (JWKS) bez sesji w pamięci serwera.
6. **[Testy]** Dlaczego w testach integracyjnych Spring Data JPA preferujemy **Testcontainers (Postgres)** zamiast wbudowanej bazy **H2**?
   * *Kryteria:* H2 różni się dialektem SQL, zachowaniem indeksów, blokad i typów od prawdziwego Postgresa — testy na H2 mogą świecić na zielono, a kod i migracje Flyway wybuchną na produkcji.
