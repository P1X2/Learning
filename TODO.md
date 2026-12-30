# TODO — Learning Hub

Lista pomysłów i usprawnień do wdrożenia w przyszłości (m.in. integracja z **Obsidianem**).

---

## Obsidian — setup i wykorzystanie z repo `Learning`

### Na start
- [ ] Zainstalować **Obsidiana** i otworzyć katalog `Documents/Learning` jako Vault (*Open folder as vault*).
- [ ] Sprawdzić renderowanie notatek, wykresów `SVG`, tabelek oraz calloutów (`> [!TIP]`, `> [!NOTE]`) w `topics/radio/` i `topics/computer-science/`.
- [ ] Potwierdzić, że [`.gitignore`](.gitignore) poprawnie ignoruje `.obsidian/workspace.json`, `.obsidian/workspace-mobile.json` i `.obsidian/cache`.
- [ ] Zachować w ustawieniach Obsidiana standardowe linki Markdown (`[Nazwa](notes/plik.md)`) zamiast `[[wikilinków]]` (zgodnie z [`GEMINI.md`](GEMINI.md) — pełna zgodność z GitHubem i Antigravity).

### Usprawnienia wizualne i porządkowe
- [ ] Dodać **CSS snippet** w `.obsidian/snippets/` trzymający kolumny z częstotliwościami (i inne wąskie kolumny liczbowe) w jednej linii — docelowo pozwoli to usunąć tagi `<span style="white-space:nowrap">` z [sw-frequency-cheatsheet.md](topics/radio/notes/sw-frequency-cheatsheet.md).
- [ ] Uzupełnić **linki krzyżowe** między notatkami (np. ściągawka pasm ↔ propagacja ↔ lab anten DIY), żeby *Graph View* i *backlinks* dobrze oddawały powiązania tematów.
- [ ] Stworzyć **Obsidian Canvas** dla tematu `radio` (wizualna mapa łącząca przewodnik po Tecsunie PL-330, wykresy anten `SVG` i ściągawkę pasm `HF`).

### Pomysły pod naukę i AI
- [ ] Dodać **szablon dziennika nasłuchów (`logbook`)** w `topics/radio/` (data, godzina, częstotliwość, stacja, `dBµV`/`SNR`, antena, pogoda / `SFI` / `Kp`) — gotowe dane pod późniejszą analizę przez AI.
- [ ] Rozważyć wtyczkę **Dataview** (automatyczne spisy notatek filtrowane po `topic`, `tags` i dacie `updated` z frontmattera YAML).
- [ ] Opcjonalnie przetestować w przyszłości **lokalne wyszukiwanie semantyczne / RAG** (jeśli baza notatek mocno urośnie) — obecna struktura (`kebab-case`, jedna notatka = jeden temat, YAML) jest już pod to gotowa.
