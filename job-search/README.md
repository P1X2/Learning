# AI Job-Search & CV Pipeline

Zautomatyzowany lokalny pipeline do wyszukiwania/oceny ofert pracy, generowania dopasowanego **CV (ATS-friendly)** pod konkretne ogłoszenie oraz synchronizacji statusów i postępów nauki z [`job-search-tracker.xlsx`](job-search-tracker.xlsx).

> [!WARNING]
> **Prywatność danych:** zanim wpiszesz do [`profile/master-cv.md`](profile/master-cv.md) prawdziwy numer telefonu, adres lub wrażliwe szczegóły projektów NDA z Accenture, upewnij się, że repozytorium na GitHubie jest **prywatne** (albo dodaj `job-search/profile/master-cv.md` i `job-search/applications/` do `.gitignore`).

---

## Mapa katalogu

```text
job-search/
├── README.md                    # Ten przewodnik
├── job-search-tracker.xlsx      # Główny tracker (Widełki, Postęp CS, Tier 1, Tier 2, Retro)
├── profile/
│   ├── master-cv.md             # Jedyne źródło prawdy o Twoim doświadczeniu (zero zmyślania!)
│   └── search-criteria.yaml     # Kryteria dopasowania ofert (stack, chmura, widełki, wykluczenia)
├── prompts/
│   ├── 01-score-job-posting.md  # Prompt: ocena oferty (1–10), luki, Tier 1 / Tier 2 / Skip
│   ├── 02-tailor-cv.md          # Prompt: dopasowanie CV z master-cv.md pod ogłoszenie
│   └── 03-cover-message.md      # Prompt: krótka wiadomość do rekrutera / referral na LinkedIn
├── offers/                      # Zapisane surowe ogłoszenia (.md / .txt)
├── applications/                # Paczki aplikacyjne: <YYYY-MM-DD>-<firma>/ (posting, analysis, cv.md/html/pdf, message)
└── scripts/
    ├── match_offer.py           # Lokalny pre-filter i matcher słów kluczowych (bez zewnętrznych API)
    ├── tracker_cli.py           # CLI do Excela (add / list / update / summary / sync-cs)
    └── render_cv.py             # Konwerter cv.md -> czysty HTML A4 (ATS-safe) -> opcjonalnie PDF
```

---

## Workflow krok po kroku (End-to-End z Antigravity / AI)

### Krok 0: Jednorazowa konfiguracja
1. Uzupełnij swoje prawdziwe doświadczenie w [`profile/master-cv.md`](profile/master-cv.md) (każdą technologię, projekt z Accenture i uczciwe metryki, których potrafisz obronić na rozmowie).
2. Dostosuj minimalne widełki i wykluczenia w [`profile/search-criteria.yaml`](profile/search-criteria.yaml).

### Krok 1: Zapisz ogłoszenie
Skopiuj treść ciekawego ogłoszenia (np. z JustJoinIT, NoFluffJobs, LinkedIn) do `job-search/offers/<firma>-<rola>.md` albo wklej je prosto na czat Antigravity.

### Krok 2: Szybka ocena i filtracja (lokalnie + AI)
* **Lokalny pre-filter (natychmiastowy):**
  ```bash
  python3 job-search/scripts/match_offer.py --file job-search/offers/<plik>.md
  ```
* **Ocena merytoryczna AI:** użyj promptu [`prompts/01-score-job-posting.md`](prompts/01-score-job-posting.md) (albo poproś Antigravity: *„Oceń ofertę `offers/<plik>.md` względem `master-cv.md`”*).

### Krok 3: Dodaj ofertę do Excela i załóż paczkę aplikacyjną
```bash
python3 job-search/scripts/tracker_cli.py add \
  --tier 1 \
  --company "Acme Fintech" \
  --role "Mid Kotlin/Java Backend Developer" \
  --url "https://..." \
  --cloud GCP \
  --stack "Kotlin, Java 21, Spring Boot, Kafka, PostgreSQL, BigQuery" \
  --contract B2B \
  --min 19000 --max 24000 --currency "PLN netto" \
  --market "Produkt / Scale-up" \
  --status "Do zaaplikowania" \
  --scaffold
```
Flaga `--scaffold` automatycznie utworzy folder `job-search/applications/<dzisiaj>-acme-fintech/` z szablonami plików.

### Krok 4: Wygeneruj dopasowane CV (ATS-friendly) i wiadomość
1. Poproś Antigravity o dopasowanie CV używając [`prompts/02-tailor-cv.md`](prompts/02-tailor-cv.md) → zapis do `applications/<folder>/cv.md`.
2. Przekonwertuj `cv.md` na gotowe do druku HTML (i opcjonalnie PDF przez LibreOffice):
   ```bash
   python3 job-search/scripts/render_cv.py \
     --input job-search/applications/<folder>/cv.md \
     --output job-search/applications/<folder>/cv.html
   ```
   *(Najlepszą jakość typografii PDF uzyskasz otwierając `cv.html` w przeglądarce → `Cmd+P` → `Save as PDF`, marginesy `Default`/`None`, bez nagłówków/stopek przeglądarki. Flaga `--pdf` używa lokalnego LibreOffice).*
3. Wygeneruj krótką wiadomość do rekrutera / o referral wg [`prompts/03-cover-message.md`](prompts/03-cover-message.md).

### Krok 5: Aktualizuj statusy i postępy nauki CS
```bash
# Oznacz jako wysłane (automatycznie wpisuje dzisiejszą datę)
python3 job-search/scripts/tracker_cli.py update \
  --tier 1 --company "Acme Fintech" --status "Wysłana" --applied-today \
  --next-step "Follow-up za 5 dni"

# Podsumowanie lejka rekrutacyjnego i postępu nauki
python3 job-search/scripts/tracker_cli.py summary

# Synchronizacja liczby plików i odhaczonych zadań [x] z roadmap.md do zakładki "Postęp nauki CS"
python3 job-search/scripts/tracker_cli.py sync-cs
```

> [!TIP]
> **Zamykaj Excela przed uruchamianiem `tracker_cli.py`:** Excel blokuje zapis otwartego pliku (i może nadpisać zmiany wprowadzone skryptem przy ponownym zapisaniu).

---

## Wyszukiwanie ofert (półautomat)

Ze względów na regulaminy i zabezpieczenia anty-botowe portali (LinkedIn/JustJoinIT/NoFluffJobs), najstabilniejszy pipeline to:
1. Zapisane alerty mailowe / filtry RSS na **NoFluffJobs**, **JustJoinIT**, **Bulldogjob** i **LinkedIn** (`Java`/`Kotlin`, `Spring`, `GCP`/`Azure`, `Mid`).
2. Wrzucanie obiecujących linków lub treści ogłoszeń do `offers/` (lub na czat Antigravity, by oceniło i dopisało je przez `tracker_cli.py`).
