---
title: Programowanie imperatywne vs reaktywne (Spring MVC, WebFlux, Coroutines, Virtual Threads)
topic: computer-science
tags:
  - reactive
  - imperative
  - webflux
  - virtual-threads
  - coroutines
updated: 2026-12-30
---

# Programowanie imperatywne vs reaktywne

Jedno z najczęstszych pytań architektonicznych na rozmowach Mid/Senior brzmi: *„Kiedy warto użyć Spring WebFlux (programowania reaktywnego), a kiedy zostać przy klasycznym Spring MVC — i jak zmieniają to Kotlin Coroutines oraz Java 21 Virtual Threads?”*.

---

## 1. Model imperatywny (blokujący — klasyczny Spring MVC)

* **Jak działa:** model **Thread-per-Request**. Serwer (Tomcat) ma pulę wątków roboczych (np. 200 wątków). Gdy przychodzi zapytanie HTTP, dostaje swój wątek aż do wysłania odpowiedzi.
* **Gdzie jest wąskie gardło:** gdy wątek czeka 300 ms na odpowiedź z PostgreSQL albo zewnętrznego API, **stoi bezczynnie**, ale nadal zajmuje ~1 MB pamięci i blokuje miejsce w puli. Jeśli przyjdzie 500 równoczesnych powolnych zapytań, 300 z nich utknie w kolejce.
* **Zalety:** prosty, liniowy kod (`if/else`, `try/catch`), świetny debuger i czytelne stack trace'y, dojrzały ekosystem (JDBC, Hibernate/JPA, Spring Security).

---

## 2. Model reaktywny (nieblokujący — Spring WebFlux + Project Reactor)

* **Jak działa:** opiera się na **Event Loop** (Netty) — bardzo małej liczbie wątków (zwykle tyle, ile rdzeni CPU, np. 4–8). Wątek **nigdy nie czeka** na I/O: wysyła żądanie sieciowe i rejestruje callback/subskrypcję, a sam od razu obsługuje kolejny request.
* **Główne typy w Project Reactor:**
  * `Mono<T>` — strumień zwracający **0 lub 1 element** (odpowiednik pojedynczej wartości lub `Optional` w czasie).
  * `Flux<T>` — strumień zwracający **0 do N elementów** (ciąg zdarzeń).
* **Backpressure:** mechanizm z Reactive Streams, w którym konsument sam informuje producenta, ile danych jest w stanie przyjąć (`request(n)`), zamiast dać się zalać i wywalić z OOM.
* **Krytyczne pułapki WebFluxa (pytanie pułapka!):**
  1. **Jedno blokujące wywołanie zabija wszystko:** jeśli w ścieżce WebFlux wywołasz klasyczne JDBC/Hibernate, `RestTemplate` albo `Thread.sleep()`, zablokujesz wątek Event Loopa! Cały serwer z 4 wątkami stanie w miejscu. Dlatego WebFlux wymaga nieblokującego drivera do wszystkiego (**R2DBC** do SQL, `WebClient` do HTTP, reaktywny driver Redis/Mongo).
  2. **Trudne debugowanie i krzywa uczenia:** długie łańcuchy `.flatMap().switchIfEmpty().onErrorResume()` mają nieczytelne stack trace'y i utrudniają propagację kontekstu (np. MDC do logów, SecurityContext).

---

## 3. Jak w to wchodzą Kotlin Coroutines i Java 21 Virtual Threads?

Dziś na rynku widzisz wyraźny odwrót od „pisania wszystkiego w WebFluxie dla samej mody”, bo pojawiły się **lepsze ergonomicznie alternatywy**:

| Podejście | Styl pisania kodu | Model pod spodem | Kiedy wybrać? |
| :--- | :--- | :--- | :--- |
| **Spring MVC (klasyczne wątki)** | Imperatywny (`try/catch`, pętle) | Thread-per-request (pula OS) | Standardowe systemy CRUD/biznesowe o normalnym ruchu, pełne JPA/Hibernate |
| **Spring MVC + Java 21 Virtual Threads** | Imperatywny (identyczny jak wyżej!) | Wątki wirtualne JVM (odmontowywanie przy I/O) | Gdy masz dużo równoległych wywołań I/O, ale chcesz zostać przy **JDBC/JPA** i prostym kodzie imperatywnym |
| **Spring WebFlux + Kotlin Coroutines** | Imperatywny (`suspend fun`, `try/catch`) | Event Loop (Netty) + state machine | Świetny kompromis w Kotlinie: wydajność nieblokującego I/O bez piekła operatorów `Mono`/`Flux` |
| **Spring WebFlux (Reactor `Mono`/`Flux`)** | Deklaratywny / reaktywny (strumienie) | Event Loop (Netty) + Backpressure | Streaming danych (SSE, WebSockets), API Gateway, ekstremalnie wysokie obciążenie z kontrolą backpressure |

---

## 4. Krótkie podsumowanie „jak odpowiedzieć na rozmowie”

> *„Programowanie reaktywne daje ogromną skalowalność przy wysokim obciążeniu I/O dzięki pętli zdarzeń i backpressure, ale wymaga w pełni nieblokującego stosu (R2DBC, WebClient) i utrudnia debugowanie. Jeśli nie budujemy serwisu streamingowego ani API Gatewaya, w projektach Javowych z 21+ dziś preferowałbym Spring MVC z Virtual Threads, a w Kotlinie — korutyny (które pozwalają pisać czytelny kod sekwencyjny nad nieblokującym silnikiem lub `Flow` tam, gdzie potrzebujemy strumieni).”*
