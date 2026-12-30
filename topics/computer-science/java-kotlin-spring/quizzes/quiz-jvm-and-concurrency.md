---
title: Quiz interaktywny — JVM, Kolekcje i Concurrency
topic: computer-science
tags:
  - quiz
  - jvm
  - concurrency
  - java
updated: 2026-12-30
---

# Quiz: JVM, Kolekcje i Concurrency

> [!NOTE]
> **Instrukcja dla Antigravity:** W Fazie 1 generuj interaktywny quiz HTML (`Generative UI` — radio/checkboxy), a w Fazie 2 zadawaj pytania otwarte **po jednym**, czekaj na odpowiedź użytkownika, oceń ją wg kryteriów i wyjaśnij szczegóły zanim przejdziesz do następnego pytania.

---

## Bank pytań (7 pytań)

1. **[Pamięć JVM]** Gdzie trafiają: **zmienna lokalna** `int x = 5`, obiekt `new Order()`, oraz definicja/bajtkod klasy `Order`? Dlaczego w Kubernetesie aplikacja z `-Xmx1024m` i limitem kontenera `1Gi` może dostać `OOMKilled`?
   * *Kryteria:* Stack vs Heap vs Metaspace; pamięć poza Heapem (Metaspace, stosy wątków, Direct ByteBuffers, Code Cache JIT).
2. **[Wycieki pamięci]** Jak może powstać wyciek pamięci w Javie, skoro działa Garbage Collector? Podaj 2 konkretne przykłady z backendu.
   * *Kryteria:* żywa referencja z GC Roots; np. nieczyszczone `ThreadLocal` w puli wątków, statyczne cache bez TTL/limitu, niezamknięte zasoby/listenery.
3. **[HashMap & Kontrakt]** Co się stanie, jeśli zmodyfikujesz pole obiektu będącego kluczem w `HashMap`, biorące udział w `hashCode()`?
   * *Kryteria:* nowy `hashCode` wskaże inny bucket, `get()` zwróci `null`, obiekt „ginie” w mapie i nie da się go usunąć.
4. **[ConcurrentHashMap]** Czym różni się `ConcurrentHashMap` od `Collections.synchronizedMap`, i czy `if (!map.containsKey(k)) map.put(k, v)` na `ConcurrentHashMap` jest bezpieczne wątkowo?
   * *Kryteria:* lockowanie per bucket + CAS zamiast globalnego locka; brak kluczy/wartości `null`; operacja złożona nie jest atomowa → użyć `computeIfAbsent`.
5. **[volatile]** Czy `private volatile int counter = 0;` wystarczy, żeby 10 wątków bezpiecznie robiło `counter++`? Dlaczego?
   * *Kryteria:* nie — `volatile` daje *visibility* i *happens-before*, ale `counter++` nie jest atomowe (read-modify-write) → użyć `AtomicInteger` / `LongAdder`.
6. **[CompletableFuture]** Jaka jest różnica między `thenApply` a `thenCompose`, i dlaczego warto przekazywać własny `Executor` do metod `*Async`?
   * *Kryteria:* `thenApply` (`T -> U`) vs `thenCompose` (`T -> CompletableFuture<U>`, spłaszczenie); domyślnie używa wspólnego `ForkJoinPool.commonPool()`, który łatwo zapchać blokującym I/O.
7. **[Virtual Threads]** Kiedy Virtual Threads z Javy 21 dają ogromny zysk, kiedy nie pomagają wcale, i czym był problem *pinning* przy `synchronized`?
   * *Kryteria:* świetne do **I/O-bound** (odmontowanie z *carrier threada*), brak zysku przy **CPU-bound**; *pinning* = przybicie wątku wirtualnego do carrier threada wewnątrz `synchronized` przy I/O (przed Java 24).
