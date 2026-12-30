---
title: Concurrency w Javie, JMM, CompletableFuture i Virtual Threads (Java 21)
topic: computer-science
tags:
  - java
  - concurrency
  - virtual-threads
  - jmm
updated: 2026-12-30
---

# Concurrency w Javie i Virtual Threads (Java 21)

---

## 1. Java Memory Model (JMM) i synchronizacja

* **Dwa główne problemy wielowątkowości:**
  1. **Visibility:** wątek B czyta starą wartość zmiennej ze swojego cache CPU L1/L2, nie widząc zapisu wątku A.
  2. **Race Condition (Atomowość):** operacje złożone jak `count++` (odczyt → +1 → zapis) przeplatają się między wątkami, gubiąc aktualizacje.
* **`volatile`:** gwarantuje *visibility* i zakazuje kompilatorowi/CPU przestawiania instrukcji (*happens-before*), **NIE** zapewnia atomowości (do prostych liczników użyj `AtomicInteger` / `LongAdder` opartych o **CAS**).
* **`synchronized` vs `ReentrantLock`:** `ReentrantLock` oferuje dodatkowo `tryLock(timeout)`, przerywanie czekającego wątku (`lockInterruptibly()`), kolejkowanie *fair* oraz wiele warunków `Condition`.

---

## 2. `ThreadPoolExecutor` i `CompletableFuture`

* **Pułapki `Executors`:** `newFixedThreadPool` ma **nieograniczoną kolejkę** (`LinkedBlockingQueue`), co przy zalaniu żądaniami kończy się OOM; `newCachedThreadPool` nie ma limitu wątków. Na produkcji konfiguruj jawnie `ThreadPoolExecutor` (lub wirtualne wątki dla I/O).
* **`CompletableFuture`:**
  * `thenApply` — synchroniczna transformacja wyniku (`T -> U`).
  * `thenCompose` — spłaszczenie kolejnego `CompletableFuture` (`T -> CompletableFuture<U>`, jak `flatMap`).
  * `orTimeout()` / `completeOnTimeout()` (Java 9+) — pilnuj timeoutów i **przekazuj własny `Executor`**, żeby nie blokować `ForkJoinPool.commonPool()`.

---

## 3. Virtual Threads (Java 21, Project Loom)

* **Wątek platformowy:** mapuje się 1:1 na wątek systemu OS (~1 MB stosu, kosztowne przełączanie kontekstu — limit kilku tysięcy wątków).
* **Wątek wirtualny:** lekki obiekt zarządzany przez JVM, montowany (*mounted*) na puli wątków nośnych (*carrier threads*). Gdy wywoła blokującą operację I/O (HTTP, JDBC, `Thread.sleep`), JVM **odmontowuje** go i uwalnia *carrier thread* dla innego wątku wirtualnego!
* **Kiedy używać:** wysoka równoległość **I/O-bound** (dziesiątki tysięcy zapytań sieciowych w czytelnym stylu imperatywnym). **Nie** przyspiesza obliczeń **CPU-bound**!
* **Pułapka *pinning*:** przed Java 24 wejście w `synchronized` z blokującym I/O w środku „przybijało” wątek wirtualny do *carrier threada* — w takich miejscach używaj `ReentrantLock` (w Java 24 JEP 491 usuwa pinning na `synchronized`).
* **Nie puluj wątków wirtualnych!** Twórz nowy dla każdego zadania (`Executors.newVirtualThreadPerTaskExecutor()`), a do ograniczania równoległości używaj `Semaphore` zamiast małej puli.
