---
title: Wzorce projektowe na backendzie (Java / Kotlin / Spring)
topic: computer-science
tags:
  - design-patterns
  - java
  - kotlin
  - spring
updated: 2026-12-30
---

# Wzorce projektowe w praktyce backendowej

Na rozmowach nie musisz recytować wszystkich 23 wzorców GoF (*Gang of Four*). Musisz świetnie znać te **7 wzorców**, które faktycznie żyją w kodzie Java/Kotlin i we wnętrznościach Springa.

---

| Wzorzec | Kategoria | Po co istnieje? | Gdzie widzisz go w Javie / Kotlinie / Springu |
| :--- | :--- | :--- | :--- |
| **Strategy** | Czynnościowy | Wymienne algorytmy za wspólnym interfejsem (realizacja **OCP**) | `Comparator`, różne strategie rabatowe / wysyłki powiadomień wstrzykiwane jako `List<Strategy>` (z mapą po enumie budowaną w konstruktorze) lub `Map<String, Strategy>` (klucz = nazwa beana) w Springu |
| **Proxy** | Strukturalny | Opakowuje obiekt docelowy, by dodać logikę przed/po wywołaniu (transakcje, cache, bezpieczeństwo) | **Spring AOP** (`@Transactional`, `@Async`, `@Cacheable` — JDK Dynamic Proxy / CGLIB) |
| **Decorator** | Strukturalny | Dynamiczne dokładanie warstw zachowania bez dziedziczenia | `BufferedInputStream(FileInputStream)`, `HttpServletRequestWrapper`, dekoratory dodające metryki/logging wokół klienta |
| **Adapter** | Strukturalny | Tłumaczy niekompatybilny interfejs zewnętrzny na interfejs oczekiwany przez domenę | Adaptery w Architekturze Heksagonalnej (np. `StripeClientAdapter` implementujący `PaymentPort`), `HandlerAdapter` w Spring MVC |
| **Builder** | Kreacyjny | Czytelne tworzenie obiektów z wieloma polami opcjonalnymi | `HttpRequest.newBuilder()`, `UriComponentsBuilder`, Lombok `@Builder` (w Kotlinie często zastępowany przez **named arguments + default values**!) |
| **Factory Method / Abstract Factory** | Kreacyjny | Ukrywa logikę tworzenia konkretnej implementacji | GoF: `Collection.iterator()`, `FactoryBean`, `DocumentBuilderFactory` / `BeanFactory` *(obok tego *Static Factory Methods* z Effective Java: `List.of()`, `Executors.newVirtualThreadPerTaskExecutor()`)* |
| **Template Method** | Czynnościowy | Definiuje szkielet algorytmu w klasie bazowej, delegując kroki do podklas (lub callbacków) | Klasyczne dziedziczenie: `HttpServlet`, `OncePerRequestFilter`; wariant z callbackami/kompozycją: `JdbcTemplate` (a zamiast `RestTemplate` dziś `RestClient`/`WebClient`) |

> [!TIP]
> **Pułapka z Singletonem:** wzorzec **Singleton (GoF)** zapewnia 1 instancję na cały *ClassLoader* (trudny do mockowania i trzyma globalny stan). **Singleton Scope w Springu** to zupełnie co innego — to 1 instancja beana na `ApplicationContext`, zarządzana przez kontener i wstrzykiwana przez DI (bez problemu tworzysz nowe instancje w testach jednostkowych).
