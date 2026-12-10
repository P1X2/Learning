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

## Zasady dla ćwiczeń (`labs/`)

* Każdy osobny eksperyment lub mini-projekt trzymaj w podkatalogu `topics/<topic>/labs/<lab-name>/` z krótkim `README.md` (szablon: [`_templates/lab-readme.md`](_templates/lab-readme.md)).
* Nie commituj środowisk wirtualnych (`.venv/`), `node_modules/` ani plików `.env` z sekretami.

---

## Zasady Git

* Domyślna gałąź: `main`.
* Commity pisz po angielsku w stylu Conventional Commits, np.:
  * `docs(radio): add Tecsun PL-330 quick guide`
  * `feat(python): add async scraper lab`
  * `chore: update templates`
