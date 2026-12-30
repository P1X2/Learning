---
title: Zależności Spring Boot, Spring Security, Resilience4j i Testcontainers
topic: computer-science
tags:
  - spring-boot
  - spring-security
  - resilience4j
  - testcontainers
updated: 2026-12-30
---

# Zależności Spring Boot, Security i Odporność

Mapa najważniejszych starterów i bibliotek z ogłoszeń o pracę Java/Kotlin Backend.

---

## 1. Kluczowe zależności Springowe (Co do czego służy)

| Zależność | Rola w projekcie i o co pytają na rozmowie |
| :--- | :--- |
| `spring-boot-starter-web` / `webflux` | Kontrolery REST, Jackson JSON, globalna obsługa błędów przez `@RestControllerAdvice` + `ProblemDetail` (RFC 9457 / następca RFC 7807) |
| `spring-boot-starter-validation` | Bean Validation (`@Valid`, `@NotBlank`, `@Positive` — od Spring Boot 2.3 **nie** jest już wciągane automatycznie przez `starter-web`!) |
| `spring-boot-starter-security` + `oauth2-resource-server` | `SecurityFilterChain`, uwierzytelnianie bezstanowe **JWT**, różnica **Authentication** vs **Authorization**, OAuth2 / OIDC |
| `spring-boot-starter-data-jpa` + `flyway` | Repozytoria, Hibernate, wersjonowanie schematu SQL (zawsze Flyway/Liquibase, nigdy `ddl-auto=update`) |
| `spring-kafka` | `@KafkaListener`, `KafkaTemplate`, konfiguracja DLQ i serializacji |
| `spring-boot-starter-actuator` + `micrometer-registry-prometheus` | `/actuator/health/liveness` & `readiness` dla K8s, metryki JVM/HTTP/HikariCP dla Prometheusa |
| `resilience4j-spring-boot3` | Circuit Breaker, Retry (tylko dla operacji **idempotentnych** + exponential backoff + jitter), Rate Limiter, TimeLimiter |
| `RestClient` (Spring 6.1+) / `WebClient` | Nowoczesne klienty HTTP z jawnymi timeoutami (`connectTimeout`, `readTimeout`) zamiast przestarzałego `RestTemplate` |

---

## 2. Spring Security w pigułce

* Każde żądanie przechodzi przez **`SecurityFilterChain`** zanim trafi do `DispatcherServlet` i kontrolera.
* W mikroserwisach REST używamy trybu **stateless** (`SessionCreationPolicy.STATELESS`) + weryfikacji podpisanych tokenów **JWT** (klucz publiczny z serwera autoryzacji przez **JWKS**, np. Keycloak / Auth0 / Cognito).
* **Authentication (401):** kim jesteś (sprawdzenie tokenu/hasła).
* **Authorization (403):** czy masz uprawnienia (`@PreAuthorize("hasRole('ADMIN')")` / `requestMatchers`).

---

## 3. Testcontainers w testach integracyjnych

Zamiast testować JPA na oszukanej bazie H2 w pamięci, `org.testcontainers:postgresql` + `@ServiceConnection` (Spring Boot 3.1+) stawia prawdziwego Postgresa/Kafkę w Dockerze na czas testów — wyłapuje błędy dialektu SQL, migracji Flyway i zapytań natywnych.
