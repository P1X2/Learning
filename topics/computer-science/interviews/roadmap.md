# Roadmapa Master: Przygotowania do rozmów (Java / Kotlin)

**Cel:** Od Nowego Roku (~4–6 h/tydzień) w **6 miesięcy** (styczeń – czerwiec) dojść do gotowości na oferty **Mid / wczesny Senior Backend Developer** w firmach produktowych, scale-upach, Big Tech i na kontraktach B2B.

**Status ogólny:** `0 / 6 miesięcy ukończonych`

---

## Sugestia na start: od czego zacząć w Tygodniu 1?

Nie próbuj uczyć się wszystkiego naraz (np. Kafki, Kubernetesa i Programowania Dynamicznego w pierwszym tygodniu). Na start wybierz **najprostsze zwycięstwo budujące rozpęd**:

1. **Decyzja nr 1 — rotacja języków (Kotlin + Java jako główne, Python jako uzupełnienie):**
   * Ponieważ chcesz znać wszystkie trzy, w zadaniach DSA stosuj prostą rotację **2:2:1** — np. 2 zadania w **Kotlinie**, 2 w **Javie**, 1 w **Pythonie** (lub pierwsze podejście w Kotlinie/Javie, a powtórka w Pythonie).
   * *Uwaga praktyczna pod Miesiąc 5–6:* w zadaniach backendowych (Spring, Concurrency, JPA) trzymaj się wyłącznie **Javy i Kotlina**, a przed samym live codingiem w konkretnej firmie wybierz jeden główny język (Kotlin albo Java), żeby pod stresem nie mylić metod kolekcji (np. `len()` vs `.size` vs `.length`).
2. **Tor A — Pierwszy kontakt z algorytmami (Wtorek, ~75 min):**
   * Przeczytaj [`01-big-o-complexity.md`](../algorithms-and-data-structures/notes/01-big-o-complexity.md) i [`02-arrays-and-hashing.md`](../algorithms-and-data-structures/notes/02-arrays-and-hashing.md).
   * Zakoduj 2 pierwsze zadania rozgrzewkowe: [`03a-reverse-array-in-place.md`](../algorithms-and-data-structures/exercises/03a-reverse-array-in-place.md) oraz [`02a-valid-anagram.md`](../algorithms-and-data-structures/exercises/02a-valid-anagram.md).
3. **Tor B — Pierwszy dział domenowy (Czwartek + Sobota, ~2,5 h):**
   * Zacznij od [`networking-containers-and-os/`](../networking-containers-and-os/README.md) — jest najkrótszy, szybko daje poczucie „odhaczonego działu” i od razu przydaje się do stawiania lokalnie Postgresa/Redisa w Dockerze w kolejnych miesiącach!
   * Zrób zadania terminalowe (`dig`, `curl -v`) i przejdź przygotowany już **Quiz HTML (Faza 1)** z [`01-04-quiz-networking-http-dns.md`](../networking-containers-and-os/quizzes/01-04-quiz-networking-http-dns.md).
4. **Tor C — Pierwszy krok w Javie/JVM (Niedziela, ~45 min):**
   * Przeczytaj [`01-jvm-memory-and-gc.md`](../java-kotlin-spring/notes/01-jvm-memory-and-gc.md).

---

## Mapa postępu 6 miesięcy (powiązanie z działami CS)

### Miesiąc 1 (Styczeń): Fundamenty — Sieci, Docker, JVM + Start DSA
- [ ] **Dział Sieci/Docker:** ukończyć [`networking-containers-and-os/roadmap.md`](../networking-containers-and-os/roadmap.md) (oba quizy HTML).
- [ ] **Dział DSA (Etap 0–1):** Big-O + Arrays/Hashing, Two Pointers, Sliding Window, Stack + [`01-09-quiz-big-o-and-data-structures.md`](../algorithms-and-data-structures/quizzes/01-09-quiz-big-o-and-data-structures.md).
- [ ] **Dział Java/Kotlin:** przeczytać notatki JVM, kolekcje, nowoczesna Java, Concurrency + zadanie `04-thread-safe-rate-limiter.md`.

### Miesiąc 2 (Luty): Kotlin, Reaktywność, Spring, SOLID + Drzewa
- [ ] **Dział Java/Kotlin:** ukończyć [`java-kotlin-spring/roadmap.md`](../java-kotlin-spring/roadmap.md) (Coroutines, WebFlux vs Virtual Threads, AOP/`@Transactional`, quizy HTML).
- [ ] **Dział Inżynieria Oprogramowania:** ukończyć [`software-engineering/roadmap.md`](../software-engineering/roadmap.md) (wszystkie 5 zasad SOLID, wzorce, testy, quiz HTML).
- [ ] **Dział DSA (Etap 2):** Binary Search, LinkedList, Drzewa (DFS/BFS) — łącznie ~35–40 zadań.

### Miesiąc 3 (Marzec): Bazy Danych (SQL + NoSQL + BigQuery) + Heap/Backtracking
- [ ] **Dział Bazy Danych:** ukończyć [`databases/roadmap.md`](../databases/roadmap.md) (PostgreSQL/`EXPLAIN`, JPA N+1, CAP, MongoDB, Cassandra, Redis, BigQuery + oba quizy HTML).
- [ ] **Dział DSA (Etap 3):** Heap/PriorityQueue, Backtracking, Trie — łącznie ~50 zadań.

### Miesiąc 4 (Kwiecień): Chmura, Messaging, Terraform, K8s, System Design + CV & Bank STAR
- [ ] **Dział Chmura/Architektura:** ukończyć [`cloud-and-architecture/roadmap.md`](../cloud-and-architecture/roadmap.md) (GCP/Azure + AWS, Terraform, CI/CD, Kafka/RabbitMQ/Redis/PubSub/Service Bus, K8s Probes, Obserwowalność + 3 quizy HTML).
- [ ] **Dział DSA (Etap 4):** Grafy (BFS/DFS/Topo), Intervals, 1D DP + [`04-13-quiz-leetcode-patterns.md`](../algorithms-and-data-structures/quizzes/04-13-quiz-leetcode-patterns.md).
- [ ] **System Design:** przećwiczyć 6 case'ów wg [`04-system-design-guide.md`](notes/04-system-design-guide.md).
- [ ] **Przygotowanie aplikacyjne:** napisać nowe CV (EN) + spisać 7 historii STAR z Accenture wg [`05-accenture-consulting-to-star.md`](notes/05-accenture-consulting-to-star.md) + zrobić listę 15–20 firm (Tier 2 i Tier 1).

### Miesiąc 5 (Maj): Faza 2 Quizów (Tryb otwarty) + Runda Rozgrzewkowa
- [ ] Przejść wybrane quizy w **Fazie 2 (tryb otwarty na czacie Antigravity)**, w tym [`04-05-quiz-system-design-and-behavioral.md`](quizzes/04-05-quiz-system-design-and-behavioral.md).
- [ ] Odbyć 2–3 mock interviews (System Design + Live Coding na głos po angielsku).
- [ ] Zaaplikować do **5–6 firm Tier 2 (rozgrzewka)** i przejść min. 3–4 realne procesy.
- [ ] Po każdej rozmowie wpisać pytania i luki do [`inbox/`](inbox/) oraz zamknąć braki w notatkach.

### Miesiąc 6 (Czerwiec): Fala Docelowa i Oferty
- [ ] Zaaplikować do **8–12 firm Tier 1** (Produktowe, Scale-upy, Big Tech, kontrakty B2B — najlepiej przez referrale).
- [ ] Zsynchronizować finały procesów, porównać oferty (UoP vs B2B, zakres, rozwój) i wynegocjować warunki.
