---
title: Analiza rynku i ogłoszeń o pracę (Java / Kotlin Backend)
topic: computer-science
tags:
  - interviews
  - market-analysis
  - java
  - kotlin
updated: 2026-12-30
---

# Analiza ogłoszeń o pracę: Java / Kotlin Backend Developer

Zestawienie wymagań na podstawie ogłoszeń z polskich i europejskich portali rekrutacyjnych (**JustJoinIT**, **NoFluffJobs**, **LinkedIn**, kontrakty B2B remote) dla ról **Mid** (2–4 lata) oraz **Senior** (4–6+ lat). Dzięki tej mapie wiesz dokładnie, *dlaczego* uczysz się każdego działu Computer Science.

---

## 1. Co pojawia się w niemal każdym ogłoszeniu (Must-Have)

| Obszar | Czego szukają ogłoszenia | Jak często pytają na rozmowie | Gdzie to przerabiasz w bazie |
| :--- | :--- | :--- | :--- |
| **Java 17 / 21+** | Records, sealed classes, Streams, wyjątki, kolekcje (`HashMap`), JVM & GC, wielowątkowość, Virtual Threads | Bardzo często (prawie zawsze) | [Pamięć JVM](../../java-kotlin-spring/notes/01-jvm-memory-and-gc.md), [Nowoczesna Java](../../java-kotlin-spring/notes/03-java-modern-features.md), [Concurrency](../../java-kotlin-spring/notes/04-java-concurrency-and-virtual-threads.md) |
| **Kotlin (backend)** | Null-safety, `data`/`sealed` class, extension functions, Coroutines, `Flow`, interop z Javą | Zawsze tam, gdzie jest w tytule ogłoszenia | [Kotlin i Interop](../../java-kotlin-spring/notes/05-kotlin-language-and-interop.md), [Coroutines i Flow](../../java-kotlin-spring/notes/06-kotlin-coroutines-and-flow.md) |
| **Spring Boot** | DI/IoC, AOP i `@Transactional`, REST API, Spring Security (JWT/OAuth2), Spring Data JPA, walidacja | Zawsze | [Spring IoC/AOP](../../java-kotlin-spring/notes/08-spring-ioc-di-and-aop.md), [Zależności Springa](../../java-kotlin-spring/notes/09-spring-dependencies-and-security.md) |
| **SOLID i Clean Code** | Zasady SOLID, wzorce projektowe (Strategy, Proxy, Factory), refaktoryzacja | Bardzo często (code review / zadania) | [Inżynieria oprogramowania i SOLID](../../software-engineering/README.md) |
| **Relacyjne SQL** | PostgreSQL, indeksy (B-Tree, złożone), `EXPLAIN`, transakcje (ACID, izolacja), problem N+1 w Hibernate, Flyway | Zawsze (jedno z najczęstszych pytań praktycznych) | [Indeksy PostgreSQL](../../databases/notes/01-postgresql-indexes-and-explain.md), [JPA pod spodem](../../databases/notes/03-jpa-hibernate-internals.md) |
| **Testowanie** | JUnit 5, Mockito / MockK, testy integracyjne z **Testcontainers** (zamiast samego H2) | Bardzo często | [Piramida testów](../../software-engineering/notes/07-testing-pyramid-and-tdd.md) |
| **Docker + Git + CI/CD** | Dockerfile (multi-stage), Docker Compose, podstawy konteneryzacji i pipeline'ów | Często | [Docker vs VM](../../networking-containers-and-os/notes/06-docker-vs-virtual-machines.md) |
| **Angielski B2/C1** | Swobodna rozmowa techniczna, opis architektury, pisanie dokumentacji | Obowiązkowe niemal wszędzie | [STAR i angielski](05-accenture-consulting-to-star.md) |

---

## 2. Co odróżnia mocnego Mida i Seniora (High-Impact Differentiators)

1. **Event-Driven & Messaging (Kafka, RabbitMQ, Redis Streams, Cloud Pub/Sub, Azure Service Bus):** partycje, consumer groups, rebalancing, *at-least-once*, idempotentność konsumenta, DLQ, **Transactional Outbox**, RabbitMQ Exchange vs Kafka log → [`12-apache-kafka-fundamentals.md`](../../cloud-and-architecture/notes/12-apache-kafka-fundamentals.md), [`09-rabbitmq-fundamentals.md`](../../cloud-and-architecture/notes/09-rabbitmq-fundamentals.md), [`11-cloud-messaging-pubsub-and-service-bus.md`](../../cloud-and-architecture/notes/11-cloud-messaging-pubsub-and-service-bus.md).
2. **Programowanie reaktywne vs klasyczne vs Virtual Threads:** kiedy WebFlux/Reactor ma sens, a kiedy lepsze są Kotlin Coroutines lub Virtual Threads → [`07-imperative-vs-reactive.md`](../../java-kotlin-spring/notes/07-imperative-vs-reactive.md).
3. **Polyglot Persistence (NoSQL + Cache + Analityka):** kiedy sięgnąć po **Redis**, **MongoDB**, **Cassandrę**, **Cosmos DB** lub **BigQuery** → [`databases/`](../../databases/README.md).
4. **Chmura (GCP / Azure + AWS), Terraform, CI/CD i Kubernetes w praktyce:** Deployment, Service, Ingress, Liveness/Readiness probes, graceful shutdown, `OOMKilled`, GKE/AKS/Cloud Run, IAM, Terraform State → [`01-gcp-services-for-backend.md`](../../cloud-and-architecture/notes/01-gcp-services-for-backend.md), [`02-azure-services-for-backend.md`](../../cloud-and-architecture/notes/02-azure-services-for-backend.md), [`04-terraform-iac-basics.md`](../../cloud-and-architecture/notes/04-terraform-iac-basics.md) i [`07-kubernetes-probes-and-jvm-tuning.md`](../../cloud-and-architecture/notes/07-kubernetes-probes-and-jvm-tuning.md).
5. **Sieci, HTTP, TLS, DNS:** co się dzieje od wpisania URL do odpowiedzi, CORS, TCP/UDP, kody statusu → [`networking-containers-and-os/`](../../networking-containers-and-os/README.md).
6. **Algorytmy i Live Coding:** twardy filtr w firmach produktowych, scale-upach i Big Tech → [`algorithms-and-data-structures/`](../../algorithms-and-data-structures/README.md).

---

## 3. Różnice między typami firm (pod Twoją strategię)

| Typ firmy | Główna waga na rozmowie | Jak podejść |
| :--- | :--- | :--- |
| **Firmy produktowe / scale-upy (PL/UE)** | Praktyczny Spring/Kotlin, SQL/JPA, Kafka, czystość kodu (SOLID), średnie algorytmy lub live refactoring | Nacisk na trade-offy, testy (Testcontainers) i zrozumienie domeny |
| **Big Tech / globalne produktowe** | Algorytmy (LeetCode Medium) + System Design + Behavioral (STAR) | Najwyższy priorytet na DSA w M1–M4 i schemat System Design |
| **Zagraniczne kontrakty B2B remote** | Samodzielność, produkcja, Kubernetes/Cloud, troubleshooting, SQL, bardzo płynny angielski | Pokazuj ownership i doświadczenie produkcyjne z Accenture |
| **Software house'y / consulting** | Szeroki przegląd stacku (Java, Spring, SQL, Docker, podstawy chmury) + komunikacja z klientem | Świetna **runda rozgrzewkowa w M5** — Twoje tło z Accenture daje tu łatwe punkty |

---

## 4. Kontekst rynkowy pod Twój profil (~3 lata doświadczenia + GCP / Azure)

Według danych z **JustJoinIT**, **NoFluffJobs**, **Bulldogjob** oraz kontraktów UE B2B:

| Segment | B2B (netto + VAT) | UoP (brutto) | Co najbardziej podbija stawkę |
| :--- | :--- | :--- | :--- |
| **Mid Java / Kotlin + Spring (PL bazowy)** | **14 000 – 21 000 PLN** (~90–140 PLN/h) | **10 000 – 16 000 PLN** | Kotlin na backendzie (mniejsza podaż niż czysta Java) |
| **Mid Java / Kotlin + GCP / Azure + Kafka (PL)** | **17 000 – 24 000 PLN** | **13 000 – 17 500 PLN** | Chmura (GKE/AKS, Cloud Run/Functions, BigQuery/Cosmos DB) + Kafka (+10–15%) |
| **Mocny Mid / wczesny Senior (Produkt / Scale-up PL)** | **21 000 – 28 000 PLN** | **17 500 – 22 000+ PLN** | System Design, optymalizacja SQL/`EXPLAIN`, ownership, angielski C1 |
| **Senior Java / Kotlin (PL — punkt odniesienia, 5+ lat)** | **26 000 – 36 000+ PLN** (~150–220+ PLN/h) | **21 000 – 31 000+ PLN** | Architektura rozproszona, mentoring, Tech Lead |
| **Remote UE Nearshoring / Zachód (EUR)** | **3 500 – 6 000 EUR** (CEE) / **5 500 – 8 000 EUR** (Zachód) | — | Samodzielność, Testcontainers, K8s, live coding + komunikacja |

* **Specyfika GCP i Azure w Polsce:** poza klasycznymi projektami AWS, właśnie **GCP** (scale-upy, AdTech, nowoczesny fintech, BigQuery + GKE + Pub/Sub) i **Azure** (duże banki, ubezpieczenia, globalny consulting i enterprise — AKS + Service Bus/Event Hubs + Cosmos DB) dominują w ogłoszeniach łączących Javę/Kotlina z chmurą.
* **Zbiorczy arkusz i pipeline AI:** widełki, śledzenie aplikacji i skrypty do dopasowywania CV znajdują się w [`job-search/`](../../../../job-search/README.md) ([`job-search-tracker.xlsx`](../../../../job-search/job-search-tracker.xlsx)).
