---
title: Pamięć JVM, Garbage Collection (G1GC / ZGC) i wycieki pamięci
topic: computer-science
tags:
  - jvm
  - garbage-collection
  - memory
updated: 2026-12-30
---

# Pamięć JVM i Garbage Collection

Zrozumienie, gdzie w pamięci JVM lądują dane i jak działa Garbage Collector, jest kluczowe zarówno na rozmowach technicznych, jak i przy diagnozowaniu `OutOfMemoryError` w kontenerach Kubernetes.

---

## 1. Obszary pamięci JVM

| Obszar | Co tu trafia? | Zakres | Błąd przepełnienia |
| :--- | :--- | :--- | :--- |
| **Stack** | Ramki wywołań metod, prymitywy lokalne, referencje do obiektów | **Prywatny dla każdego wątku** | `StackOverflowError` |
| **Heap** | Obiekty (`new`), tablice. Podzielony na **Young Gen** (Eden + S0/S1) i **Old Gen** | **Współdzielony** | `OutOfMemoryError: Java heap space` |
| **Metaspace** | Metadane klas, bajtkod metod (w pamięci natywnej OS poza Heapem, od Java 8 zamiast PermGen) | **Współdzielony** | `OutOfMemoryError: Metaspace` |
| **Off-Heap / Direct** | Stosy wątków (~1 MB/wątek platformowy), bufory NIO/Netty, Code Cache JIT | Poza `-Xmx`! | `OOMKilled` przez system Linux/K8s |

---

## 2. Garbage Collection (GC)

* **Generational Hypothesis:** większość obiektów (DTO, requesty HTTP, iteratory) umiera bardzo szybko. Dlatego *Young Gen* sprzątany jest często i tanio (Minor GC), a tylko długo żyjące obiekty trafiają do *Old Gen* (Major / Mixed GC).
* **GC Roots (skąd GC wie, co jest żywe?):** aktywne wątki i zmienne na ich stosach, zmienne `static`, referencje JNI. Wszystko, do czego nie da się dojść od GC Roots, jest śmieciem.
* **G1GC (domyślny od Java 9):** dzieli Heap na tysiące regionów i zbiera najpierw te najbardziej zaśmiecone (*Garbage-First*), celując w przewidywalne krótkie pauzy *Stop-The-World* (domyślnie ~200 ms).
* **ZGC / Shenandoah (Java 17/21+):** kolektory niskoopóźnieniowe (pauzy < 1 ms niemal niezależnie od wielkości sterty — z **Generational ZGC** w Java 21 jako świetnym wyborem przy krytycznej latencji p99).

---

## 3. Wycieki pamięci w Javie mimo GC

GC nie zwolni obiektu, jeśli wciąż prowadzi do niego żywa referencja z GC Root:
1. **`ThreadLocal` w puli wątków:** wątek z puli Tomcata nie umiera po obsłudze requestu — jeśli nie wywołasz `threadLocal.remove()` w `finally`, obiekt zostaje na zawsze!
2. **Niekontrolowane cache / kolekcje `static`:** mapy bez limitu rozmiaru i TTL.
3. **Niezamknięte zasoby / listenery** (zawsze używaj `try-with-resources` w Javie / `.use { }` w Kotlinie).
