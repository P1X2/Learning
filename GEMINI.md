# GEMINI.md — Learning Hub

Minimalistyczna konfiguracja repozytorium **Learning** — osobistego huba wiedzy (Markdown pod Obsidiana i Antigravity) oraz poligonu do nauki programowania i eksperymentów technicznych.

---

## Mapa struktury

```text
Learning/
├── GEMINI.md                  # Zasady organizacji repozytorium (ten plik)
├── README.md                  # Główny spis tematów
├── _templates/                # Szablony dla nowych tematów, notatek i labów
│   ├── topic-readme.md
│   ├── note.md
│   └── lab-readme.md
└── topics/                    # Foldery tematyczne (kebab-case, po angielsku)
    └── <topic>/
        ├── README.md          # Indeks tematu (spis notatek i labów)
        ├── notes/             # Uporządkowane notatki, ściągawki, poradniki (.md)
        ├── labs/              # Ćwiczenia, skrypty, sandboxy programistyczne
        └── inbox/             # Szybkie wrzutki i brudnopisy do późniejszego porządkowania
```

* Opcjonalnie w `topics/<topic>/` można dodać `resources/` na załączniki (PDF, obrazki, schematy).
* Nowy temat zakładaj z szablonu `_templates/` i dopisuj go do tabeli w głównym [`README.md`](README.md).

---

## Konwencje językowe i nazewnictwo

* **Nazwy katalogów, plików, kodu i commity:** język angielski, format `kebab-case` dla folderów i notatek (np. `tecsun-pl330-guide.md`), a dla kodu konwencja właściwa dla danego języka (np. `snake_case` w Pythonie).
* **Treść notatek, `README.md` i `GEMINI.md`:** język polski.
* **Format linków:** używaj standardowych linków Markdown ze ścieżkami względnymi (np. `[Nazwa](notes/plik.md)`), dzięki czemu działają poprawnie zarówno w Obsidianie, jak i na GitHubie oraz w Antigravity.

---

## Zasady dla notatek (`notes/` i `inbox/`)

1. **Jedna notatka = jeden konkretny temat** (łatwiej utrzymać porządek niż w jednym długim pliku).
2. **Frontmatter YAML:** każda notatka w `notes/` powinna zaczynać się od krótkiego nagłówka zgodnego z [`_templates/note.md`](_templates/note.md) (`title`, `topic`, `tags`, `updated`).
3. **Aktualizacja indeksów:** po dodaniu lub usunięciu notatki/laba w `topics/<topic>/` zaktualizuj lokalny `topics/<topic>/README.md`.
4. **`inbox/` jako poczekalnia:** surowe notatki, linki i szybkie zapiski wrzucaj do `topics/<topic>/inbox/`, a dopiero po oczyszczeniu i podziale przenoś do `notes/`.
5. **Rzetelność techniczna:** przy specyfikacjach sprzętowych, częstotliwościach, komendach i API opieraj się na zweryfikowanych źródłach lub testach lokalnych — nie dopisuj niepewnych parametrów z pamięci.

---

## Zasady dla ćwiczeń (`labs/`) i dziedzin `computer-science/`

* Każdy osobny eksperyment lub mini-projekt trzymaj w podkatalogu `topics/<topic>/labs/<lab-name>/` z krótkim `README.md` (szablon: [`_templates/lab-readme.md`](_templates/lab-readme.md)).
* Nie commituj środowisk wirtualnych (`.venv/`), `node_modules/` ani plików `.env` z sekretami.
* W katalogu `topics/computer-science/<domain>/` obowiązuje wysoka granularność oraz ścisła współpraca z **Antigravity**:
  * **Jedno pojęcie = jedna notatka** w `notes/` (np. jeden algorytm, jedna struktura danych, jedna zasada SOLID). Notatki są jedynym źródłem prawdy (*single source of truth*) dla Obsidiana i Antigravity.
  * **Jedno zadanie = jeden plik** w `exercises/` (do samodzielnej realizacji — głównie **Kotlin i Java**, z przeplataniem **Pythonem** w DSA).
  * **Jeden temat quizu = jeden plik** w `quizzes/` — quizy przeprowadza się dwufazowo w **Antigravity**:
    1. **Faza 1 (utrwalanie):** interaktywny quiz HTML (`Generative UI` — radio/checkboxy, natychmiastowy feedback i wynik).
    2. **Faza 2 (szlif pod rozmowę):** tryb otwarty na czacie (pytanie po pytaniu bez podpowiedzi A/B/C/D).
  * **Twarda zasada numeracji (od najprostszych do najtrudniejszych):** w każdym podkatalogu `topics/computer-science/<domain>/` pliki w `notes/`, `exercises/` i `quizzes/` **zawsze** mają zsynchronizowane numeryczne prefiksy wskazujące kolejność nauki i powiązanie między plikami:
    * `notes/`: `NN-<slug>.md` (np. `01-big-o-complexity.md`, `02-arrays-and-hashing.md`).
    * `exercises/`: numer odpowiadający notatce — `NN-<slug>.md`; gdy jedna notatka ma kilka zadań: `NNa-`, `NNb-` (np. `02a-valid-anagram.md`, `02b-two-sum.md`); gdy zadanie łączy zakres notatek: `NN-MM-<slug>.md` (np. `04-06-parallel-aggregator-completable-vs-coroutines.md`).
    * `quizzes/`: dokładny zakres numerów notatek, które quiz obejmuje — `NN-MM-quiz-<slug>.md` (lub `NN-quiz-<slug>.md` dla jednej notatki).
    * **Przy dodawaniu, usuwaniu lub przenoszeniu plików** trzeba bezwzględnie utrzymać zgodność numerów między `notes/`, `exercises/`, `quizzes/`, `roadmap.md` i `README.md` oraz zaktualizować wszystkie linki.
  * **Postęp:** każda dziedzina ma `roadmap.md`, w którym odhaczamy postępy.

---

## Zasady Git

* Domyślna gałąź: `main`.
* Commity pisz po angielsku w stylu Conventional Commits, np.:
  * `docs(radio): add Tecsun PL-330 quick guide`
  * `feat(python): add async scraper lab`
  * `chore: update templates`
