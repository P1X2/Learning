# Java, Kotlin i Ekosystem Spring

Baza wiedzy domenowej na rozmowy Mid / Senior Java & Kotlin Backend — rozbita na atomowe notatki, osobne zadania praktyczne oraz interaktywne quizy.

---

## Struktura działu

* **[Roadmapa i śledzenie postępów](roadmap.md)**

### Baza wiedzy (`notes/` — 1 pojęcie = 1 plik)
| Temat | Plik | Zakres |
| :--- | :--- | :--- |
| **Pamięć JVM i GC** | [`01-jvm-memory-and-gc.md`](notes/01-jvm-memory-and-gc.md) | Stack, Heap, Metaspace, Off-Heap, G1GC vs ZGC, wycieki pamięci |
| **Kolekcje i kontrakty** | [`02-java-collections-and-contracts.md`](notes/02-java-collections-and-contracts.md) | `equals`/`hashCode`, `HashMap` pod spodem, `ConcurrentHashMap`, `ArrayList` vs `LinkedList` |
| **Nowoczesna Java (17/21)** | [`03-java-modern-features.md`](notes/03-java-modern-features.md) | `record`, `sealed`, pattern matching, Streams i pułapka `parallelStream` |
| **Concurrency i Virtual Threads** | [`04-java-concurrency-and-virtual-threads.md`](notes/04-java-concurrency-and-virtual-threads.md) | JMM, `volatile`, `ReentrantLock`, `CompletableFuture`, Virtual Threads & pinning |
| **Kotlin i Interop** | [`05-kotlin-language-and-interop.md`](notes/05-kotlin-language-and-interop.md) | Null-safety, `data`/`sealed`, `inline`/`reified`, platform types i pułapki Java↔Kotlin |
| **Coroutines i Flow** | [`06-kotlin-coroutines-and-flow.md`](notes/06-kotlin-coroutines-and-flow.md) | `suspend` (CPS), Structured Concurrency, `supervisorScope`, `Flow` vs `Channel` |
| **Imperatywne vs Reaktywne** | [`07-imperative-vs-reactive.md`](notes/07-imperative-vs-reactive.md) | Spring MVC vs WebFlux (Event Loop, Backpressure) vs Coroutines vs Virtual Threads |
| **Spring IoC, DI i AOP** | [`08-spring-ioc-di-and-aop.md`](notes/08-spring-ioc-di-and-aop.md) | Bean lifecycle, Proxy AOP, self-invocation, `@Transactional`, HikariCP |
| **Zależności Springa i Security** | [`09-spring-dependencies-and-security.md`](notes/09-spring-dependencies-and-security.md) | Startery, Spring Security (JWT/OAuth2), Resilience4j, Actuator, Testcontainers |

### Zadania praktyczne (`exercises/` — 1 zadanie = 1 plik)
* [`04-thread-safe-rate-limiter.md`](exercises/04-thread-safe-rate-limiter.md)
* [`04-06-parallel-aggregator-completable-vs-coroutines.md`](exercises/04-06-parallel-aggregator-completable-vs-coroutines.md)
* [`08-transactional-aop-self-invocation.md`](exercises/08-transactional-aop-self-invocation.md)
* [`09-resilient-http-client-retry-cb.md`](exercises/09-resilient-http-client-retry-cb.md)

### Quizy interaktywne (`quizzes/`)
* [`01-04-quiz-jvm-and-concurrency.md`](quizzes/01-04-quiz-jvm-and-concurrency.md)
* [`05-07-quiz-kotlin-and-reactive.md`](quizzes/05-07-quiz-kotlin-and-reactive.md)
* [`08-09-quiz-spring-internals.md`](quizzes/08-09-quiz-spring-internals.md)
