# Roadmapa: Java, Kotlin i Spring

**Cel:** Zrozumieć wnętrzności JVM, współbieżność (Java + Kotlin), świadomie wybierać między modelem imperatywnym a reaktywnym oraz znać mechanikę Spring Boota.

**Status ogólny:** `0 / 4 etapów ukończonych`

---

## Etap 1: JVM i Nowoczesna Java (Miesiąc 1)
- [ ] Przeczytać: [01 Pamięć JVM i GC](notes/01-jvm-memory-and-gc.md), [02 Kolekcje i kontrakty](notes/02-java-collections-and-contracts.md), [03 Nowoczesna Java](notes/03-java-modern-features.md), [04 Concurrency i Virtual Threads](notes/04-java-concurrency-and-virtual-threads.md).
- [ ] Wykonać: [04 Thread-safe Rate Limiter](exercises/04-thread-safe-rate-limiter.md).
- [ ] Zaliczyć w czacie Antigravity: [`01-04-quiz-jvm-and-concurrency.md`](quizzes/01-04-quiz-jvm-and-concurrency.md).

## Etap 2: Kotlin i Coroutines (Miesiąc 2)
- [ ] Przeczytać: [05 Kotlin i Interop](notes/05-kotlin-language-and-interop.md) oraz [06 Coroutines i Flow](notes/06-kotlin-coroutines-and-flow.md).
- [ ] Wykonać: [04-06 Równoległy agregator](exercises/04-06-parallel-aggregator-completable-vs-coroutines.md).

## Etap 3: Imperatywne vs Reaktywne (Miesiąc 2)
- [ ] Przeczytać: [07 Programowanie imperatywne vs reaktywne](notes/07-imperative-vs-reactive.md).
- [ ] Zaliczyć w czacie Antigravity: [`05-07-quiz-kotlin-and-reactive.md`](quizzes/05-07-quiz-kotlin-and-reactive.md).

## Etap 4: Spring Boot i Zależności (Miesiąc 2)
- [ ] Przeczytać: [08 Spring IoC, DI i AOP](notes/08-spring-ioc-di-and-aop.md) oraz [09 Zależności Springa i Security](notes/09-spring-dependencies-and-security.md).
- [ ] Wykonać: [08 Pułapki `@Transactional`](exercises/08-transactional-aop-self-invocation.md) oraz [09 Odporny klient HTTP](exercises/09-resilient-http-client-retry-cb.md).
- [ ] Zaliczyć w czacie Antigravity: [`08-09-quiz-spring-internals.md`](quizzes/08-09-quiz-spring-internals.md).
