# Java, Kotlin i Ekosystem Spring

Baza wiedzy domenowej na rozmowy Mid / Senior Java & Kotlin Backend — rozbita na atomowe notatki, osobne zadania praktyczne oraz interaktywne quizy.

---

## Struktura działu

* **[Roadmapa i śledzenie postępów](roadmap.md)**

### Baza wiedzy (`notes/` — 1 pojęcie = 1 plik)
| Temat | Plik | Zakres |
| :--- | :--- | :--- |
| **Pamięć JVM i GC** | [`jvm-memory-and-gc.md`](notes/jvm-memory-and-gc.md) | Stack, Heap, Metaspace, Off-Heap, G1GC vs ZGC, wycieki pamięci |
| **Kolekcje i kontrakty** | [`java-collections-and-contracts.md`](notes/java-collections-and-contracts.md) | `equals`/`hashCode`, `HashMap` pod spodem, `ConcurrentHashMap`, `ArrayList` vs `LinkedList` |
| **Nowoczesna Java (17/21)** | [`java-modern-features.md`](notes/java-modern-features.md) | `record`, `sealed`, pattern matching, Streams i pułapka `parallelStream` |
| **Concurrency i Virtual Threads** | [`java-concurrency-and-virtual-threads.md`](notes/java-concurrency-and-virtual-threads.md) | JMM, `volatile`, `ReentrantLock`, `CompletableFuture`, Virtual Threads & pinning |
| **Kotlin i Interop** | [`kotlin-language-and-interop.md`](notes/kotlin-language-and-interop.md) | Null-safety, `data`/`sealed`, `inline`/`reified`, platform types i pułapki Java↔Kotlin |
| **Coroutines i Flow** | [`kotlin-coroutines-and-flow.md`](notes/kotlin-coroutines-and-flow.md) | `suspend` (CPS), Structured Concurrency, `supervisorScope`, `Flow` vs `Channel` |
| **Imperatywne vs Reaktywne** | [`imperative-vs-reactive.md`](notes/imperative-vs-reactive.md) | Spring MVC vs WebFlux (Event Loop, Backpressure) vs Coroutines vs Virtual Threads |
| **Spring IoC, DI i AOP** | [`spring-ioc-di-and-aop.md`](notes/spring-ioc-di-and-aop.md) | Bean lifecycle, Proxy AOP, self-invocation, `@Transactional`, HikariCP |
| **Zależności Springa i Security** | [`spring-dependencies-and-security.md`](notes/spring-dependencies-and-security.md) | Startery, Spring Security (JWT/OAuth2), Resilience4j, Actuator, Testcontainers |

### Zadania praktyczne (`exercises/` — 1 zadanie = 1 plik)
* [`01-thread-safe-rate-limiter.md`](exercises/01-thread-safe-rate-limiter.md)
* [`02-parallel-aggregator-completable-vs-coroutines.md`](exercises/02-parallel-aggregator-completable-vs-coroutines.md)
* [`03-transactional-aop-self-invocation.md`](exercises/03-transactional-aop-self-invocation.md)
* [`04-resilient-http-client-retry-cb.md`](exercises/04-resilient-http-client-retry-cb.md)

### Quizy interaktywne (`quizzes/`)
* [`quiz-jvm-and-concurrency.md`](quizzes/quiz-jvm-and-concurrency.md)
* [`quiz-kotlin-and-reactive.md`](quizzes/quiz-kotlin-and-reactive.md)
* [`quiz-spring-internals.md`](quizzes/quiz-spring-internals.md)
