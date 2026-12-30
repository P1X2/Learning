# Roadmapa: Java, Kotlin i Spring

**Cel:** Zrozumieć wnętrzności JVM, współbieżność (Java + Kotlin), świadomie wybierać między modelem imperatywnym a reaktywnym oraz znać mechanikę Spring Boota.

**Status ogólny:** `0 / 4 etapów ukończonych`

---

## Etap 1: JVM i Nowoczesna Java (Miesiąc 1)
- [ ] Przeczytać: [Pamięć JVM i GC](notes/jvm-memory-and-gc.md), [Kolekcje i kontrakty](notes/java-collections-and-contracts.md), [Nowoczesna Java](notes/java-modern-features.md), [Concurrency i Virtual Threads](notes/java-concurrency-and-virtual-threads.md).
- [ ] Wykonać: [01 Thread-safe Rate Limiter](exercises/01-thread-safe-rate-limiter.md).
- [ ] Zaliczyć w czacie Antigravity: [`quiz-jvm-and-concurrency.md`](quizzes/quiz-jvm-and-concurrency.md).

## Etap 2: Kotlin i Coroutines (Miesiąc 2)
- [ ] Przeczytać: [Kotlin i Interop](notes/kotlin-language-and-interop.md) oraz [Coroutines i Flow](notes/kotlin-coroutines-and-flow.md).
- [ ] Wykonać: [02 Równoległy agregator](exercises/02-parallel-aggregator-completable-vs-coroutines.md).

## Etap 3: Imperatywne vs Reaktywne (Miesiąc 2)
- [ ] Przeczytać: [Programowanie imperatywne vs reaktywne](notes/imperative-vs-reactive.md).
- [ ] Zaliczyć w czacie Antigravity: [`quiz-kotlin-and-reactive.md`](quizzes/quiz-kotlin-and-reactive.md).

## Etap 4: Spring Boot i Zależności (Miesiąc 2)
- [ ] Przeczytać: [Spring IoC, DI i AOP](notes/spring-ioc-di-and-aop.md) oraz [Zależności Springa i Security](notes/spring-dependencies-and-security.md).
- [ ] Wykonać: [03 Pułapki `@Transactional`](exercises/03-transactional-aop-self-invocation.md) oraz [04 Odporny klient HTTP](exercises/04-resilient-http-client-retry-cb.md).
- [ ] Zaliczyć w czacie Antigravity: [`quiz-spring-internals.md`](quizzes/quiz-spring-internals.md).
