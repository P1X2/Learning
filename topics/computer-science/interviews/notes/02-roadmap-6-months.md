---
title: Plan 6-miesięczny przygotowań do rozmów (Java / Kotlin)
topic: computer-science
tags:
  - interviews
  - roadmap
  - career
updated: 2026-12-30
---

# Plan 6-miesięczny przygotowań (styczeń – czerwiec 2027)

Strategia rozpisana na **26 tygodni** przy budżecie **4–6 godzin tygodniowo** (~120–150 godzin łącznie). Ponieważ startujesz w **algorytmach i strukturach danych (DSA) od zera**, plan prowadzi DSA równolegle od 1. tygodnia małymi, stałymi krokami, a wiedzę domenową dokłada warstwami.

---

## Zasada działania: 2 tory równoległe

W każdym tygodniu pracujesz na **dwóch torach**:
1. **Tor DSA (stały, 40–50% czasu w M1–M3):** od kompletnych podstaw (Big-O, tablice, mapy) do wzorców Medium — bez skakania od razu na zadania Hard.
2. **Tor Wiedzy Domenowej (50–60% czasu):** po kolei przechodzisz kolejne katalogi z [`topics/computer-science/`](../../README.md) — czytając notatki, rozwiązując zadania praktyczne w kodzie i zaliczając quizy.

---

## Mapa 6 miesięcy

| Miesiąc | Okres | Tor DSA (Algorytmy) | Tor Wiedzy Domenowej CS | Kamień milowy |
| :--- | :--- | :--- | :--- | :--- |
| **M1** | Styczeń (tyg. 1–4) | Big-O + Tablice, HashMap/HashSet, Two Pointers, Sliding Window, Stack (15–20 zadań) | **Podstawy sieci & Dockera** + **JVM & nowoczesna Java** | Rozumiesz Big-O, rozwiązujesz podstawowe zadania na mapach; znasz TCP/HTTP/DNS/TLS, Dockera vs VM oraz pamięć JVM/GC |
| **M2** | Luty (tyg. 5–8) | Binary Search, LinkedList, Drzewa (DFS/BFS) (łącznie 35–40 zadań) | **Kotlin & Coroutines** + **Imperatywne vs Reaktywne** + **Spring Boot** + **SOLID & wzorce** | Umiesz wytłumaczyć `@Transactional`, AOP, SOLID, Coroutines vs WebFlux vs Virtual Threads; rozwiązujesz proste drzewa |
| **M3** | Marzec (tyg. 9–12) | Heap / Priority Queue, Backtracking, Tries (łącznie ~50 zadań) | **Bazy danych** (PostgreSQL/EXPLAIN/N+1, MongoDB, Cassandra, Redis, Cosmos DB, BigQuery) | Umiesz dobrać bazę do problemu, wyjaśnić indeksy B-Tree, N+1, partycjonowanie w Cassandrze i kolumnowość BigQuery |
| **M4** | Kwiecień (tyg. 13–16) | Grafy (BFS/DFS/Topo Sort), Intervals, 1D DP (łącznie ~65 zadań + powtórki) | **Chmura & Architektura** (GCP/Azure + AWS, Terraform, CI/CD, Kafka/RabbitMQ/Redis/PubSub, K8s, System Design) + **CV & Bank STAR** | Przećwiczone 5–6 case'ów System Design, napisane CV i 7 historii STAR po angielsku, lista 15–20 firm |
| **M5** | Maj (tyg. 17–21) | Powtórki 25 kluczowych zadań na czas + mówienie na głos | **Mock interviews** + **Runda rozgrzewkowa (Tier 2)** | Odbyte min. 2–3 mocki i 3–4 realne procesy w firmach 2. wyboru; wszystkie luki spisane w `inbox/` i poprawione |
| **M6** | Czerwiec (tyg. 22–26) | Szybkie rozgrzewki przed konkretnymi rozmowami | **Fala docelowa (Tier 1)** (Produktowe, Big Tech, B2B) + finały i negocjacje | 2+ oferty na stole, świadome porównanie warunków (UoP vs B2B, rola, kultura) |

---

## Powiązanie z dziedzinami w `topics/computer-science/`

* **Miesiąc 1:** [`networking-containers-and-os/`](../../networking-containers-and-os/README.md) → [`algorithms-and-data-structures/`](../../algorithms-and-data-structures/README.md) (faza 1) → [`java-kotlin-spring/`](../../java-kotlin-spring/README.md) (JVM & Java).
* **Miesiąc 2:** [`java-kotlin-spring/`](../../java-kotlin-spring/README.md) (Kotlin, reaktywność, Spring Boot) + [`software-engineering/`](../../software-engineering/README.md) (SOLID i wzorce) + DSA (faza 2).
* **Miesiąc 3:** [`databases/`](../../databases/README.md) + DSA (faza 3).
* **Miesiąc 4:** [`cloud-and-architecture/`](../../cloud-and-architecture/README.md) + [`04-system-design-guide.md`](04-system-design-guide.md) + [`05-accenture-consulting-to-star.md`](05-accenture-consulting-to-star.md) + DSA (faza 4).
* **Miesiąc 5–6:** Powtórki quizów i zadań ze wszystkich katalogów + realne procesy rekrutacyjne.

> [!TIP]
> **Nie czekaj z pierwszą rozmową do czerwca!** Najczęstszy błąd to uczenie się w próżni przez 6 miesięcy i spalenie wymarzonej firmy na pierwszej rozmowie przez stres. W **Miesiącu 5** aplikujesz do 5–6 firm z „drugiej ligi” priorytetów wyłącznie po to, by oswoić się z formułą i wyłapać braki.
