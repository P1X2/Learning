---
title: Spring Boot — IoC/DI, cykl życia beana, Proxy AOP i @Transactional
topic: computer-science
tags:
  - spring-boot
  - aop
  - transactions
  - di
updated: 2026-12-30
---

# Spring IoC / DI, Proxy AOP i `@Transactional`

---

## 1. Kontener IoC / DI i cykl życia Beana

* **`ApplicationContext`:** główny kontener Springa zarządzający beanami (tworzenie, wstrzykiwanie zależności, AOP, zdarzenia).
* **Wstrzykiwanie przez konstruktor (zalecane):** wymusza niemutowalność (`final`/`val`), jawnie pokazuje wszystkie zależności (łatwo wykryć łamanie SRP!) i umożliwia testy jednostkowe bez Springa.
* **Scope'y beanów:** domyślny **`singleton`** = 1 instancja per `ApplicationContext`. Beany **muszą być bezstanowe**! (Trzymanie danych per-request w polu beana powoduje wyścigi między użytkownikami). Inne scope'y: `prototype`, `request`, `session`.
* **Auto-konfiguracja:** `@EnableAutoConfiguration` sprawdza `classpath` (`@ConditionalOnClass`, `@ConditionalOnMissingBean`) i automatycznie rejestruje `DataSource`, `ObjectMapper`, `SecurityFilterChain` itd.

---

## 2. Spring AOP i pułapki `@Transactional`

Spring realizuje `@Transactional`, `@Async`, `@Cacheable` owijając beana w obiekt **Proxy** (JDK Dynamic Proxy dla interfejsów lub **CGLIB** przez podklasę).

1. **Pułapka Self-Invocation:** wywołanie `this.innerMethod()` wewnątrz tej samej klasy **omija Proxy**, więc `@Transactional` / `@Async` / `@Cacheable` na `innerMethod()` w ogóle się nie uruchomi! Rozwiązanie: przenieść metodę do osobnego beana.
2. **Domyślny rollback:** wycofuje transakcję tylko dla `RuntimeException` i `Error` (nie dla *checked exceptions* typu `IOException` bez `rollbackFor = Exception.class`).
3. **Propagacja `REQUIRES_NEW` i wyczerpanie HikariCP:** jeśli metoda zewnętrzna ma `REQUIRED` (trzyma połączenie DB nr 1) i wywołuje `REQUIRES_NEW` (potrzebuje połączenia nr 2, zanim zwolni nr 1), przy małej puli HikariCP może dojść do **zakleszczenia puli połączeń**!
4. **Długie transakcje:** nigdy nie rób wywołań zewnętrznych REST API wewnątrz `@Transactional` — blokujesz połączenie do bazy danych przez cały czas czekania na sieć.
