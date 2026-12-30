# Computer Science

Baza wiedzy z informatyki i inżynierii oprogramowania zaprojektowana pod **Obsidiana** (czytelne, atomowe notatki) oraz ścisłą współpracę z **Antigravity** (*single source of truth*, sesje *drill-down* i interaktywne quizy na czacie).

---

## Zasady pracy z tą bazą (Obsidian + Antigravity)

1. **Jedno pojęcie = jedna notatka (`notes/`):** każdy algorytm, struktura danych, zasada SOLID czy komponent ma własny, dokładny plik Markdown.
2. **Jedno zadanie = jeden plik (`exercises/`):** zadania kodowe piszesz z rotacją języków (**Kotlin i Java** jako priorytet pod rekrutację + **Python** dla utrzymania sprawności w DSA/skryptach), a na czacie możesz prosić Antigravity o code review i wskazówki.
3. **Interaktywne quizy dwufazowe (`quizzes/`):**
   * **Faza 1 (start / utrwalanie):** poproś Antigravity o **quiz HTML** z wybranego pliku (np. *„Wygeneruj quiz HTML z `01-04-quiz-networking-http-dns.md`”*) — dostajesz klikalny test (jednokrotny i wielokrotny wybór, wyjaśnienia, wynik).
   * **Faza 2 (symulacja rozmowy):** gdy poczujesz się pewniej, poproś o **tryb otwarty** (*„Przepytaj mnie otwarcie z `01-07-quiz-solid-and-patterns.md`”*) — Antigravity zada pytania po jednym bez opcji A/B/C/D, oceni odpowiedź i pogłębi braki.
4. **Drill-down na czacie:** gdy czegoś nie rozumiesz w notatce, rozpisujemy to na czacie i dopisujemy wnioski z powrotem do odpowiedniego pliku w `notes/`, żeby zawsze istniała **jedna wersja świata**.
5. **Twarda zasada numeracji (od najprostszych do najtrudniejszych):** notatki mają prefiksy `NN-`, odpowiadające im zadania `NN-` (lub `NNa-`/`NNb-` / zakres `NN-MM-`), a quizy dokładny zakres notatek `NN-MM-quiz-`. Pełny opis w [`GEMINI.md`](../../GEMINI.md).

---

## Dziedziny Computer Science

| Dziedzina | Katalog | Zakres | Roadmapa |
| :--- | :--- | :--- | :--- |
| **Algorytmy i struktury danych** | [`algorithms-and-data-structures/`](algorithms-and-data-structures/README.md) | Big-O, struktury danych, wzorce LeetCode (1 plik = 1 wzorzec/struktura) | [Roadmapa DSA](algorithms-and-data-structures/roadmap.md) |
| **Inżynieria oprogramowania i SOLID** | [`software-engineering/`](software-engineering/README.md) | Każda zasada SOLID osobno, wzorce projektowe, piramida testów | [Roadmapa SE](software-engineering/roadmap.md) |
| **Java, Kotlin i Spring** | [`java-kotlin-spring/`](java-kotlin-spring/README.md) | JVM/GC, kolekcje, Concurrency, Coroutines, imperatywne vs reaktywne, Spring AOP/Security | [Roadmapa Java/Kotlin](java-kotlin-spring/roadmap.md) |
| **Bazy danych** | [`databases/`](databases/README.md) | PostgreSQL/JPA, CAP, MongoDB, Cassandra, Redis, BigQuery | [Roadmapa Baz Danych](databases/roadmap.md) |
| **Chmura i architektura** | [`cloud-and-architecture/`](cloud-and-architecture/README.md) | AWS & GCP, Kafka + Outbox, Kubernetes, Obserwowalność | [Roadmapa Cloud](cloud-and-architecture/roadmap.md) |
| **Sieci, kontenery i systemy** | [`networking-containers-and-os/`](networking-containers-and-os/README.md) | TCP/UDP, DNS/domeny, HTTP/TLS, CORS/gRPC, Docker vs VM, Linux | [Roadmapa Sieci/Docker](networking-containers-and-os/roadmap.md) |

---

## Rekrutacja i plan nauki (`interviews/`)

| Dokument | Opis |
| :--- | :--- |
| [Centrum przygotowań do rozmów](interviews/README.md) | Główny indeks sekcji rekrutacyjnej Java/Kotlin Developer |
| [Roadmapa Master (6 miesięcy + start w Tygodniu 1)](interviews/roadmap.md) | Zbiorczy tracker postępów łączący wszystkie dziedziny CS i sugestię na pierwszy tydzień |
| [Analiza rynku i ogłoszeń (2025–2026)](interviews/notes/01-market-analysis-java-kotlin.md) | Wymagania z JustJoinIT, NoFluffJobs i rynku B2B (Must-Have vs Nice-to-Have) |
| [Plan 6-miesięczny (styczeń–czerwiec)](interviews/notes/02-roadmap-6-months.md) | Strategia startująca od Nowego Roku, fazy, kamienie milowe i runda rozgrzewkowa |
| [Rytm tygodniowy i checklista zadań](interviews/notes/03-weekly-routine-and-tasks.md) | Harmonogram 4–6 h/tydzień oraz lista zadań na każdy miesiąc |
| [System Design na rozmowach](interviews/notes/04-system-design-guide.md) | Schemat 45-minutowej rozmowy i 6 obowiązkowych case'ów |
| [Accenture, format STAR i negocjacje](interviews/notes/05-accenture-consulting-to-star.md) | Sprzedaż tła konsultingowego, 7 historii STAR po angielsku, zasady CV |
