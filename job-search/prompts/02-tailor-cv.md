# Prompt 02: Dopasowanie CV pod konkretną ofertę (ATS-Friendly, Zero Halucynacji)

Użyj tego promptu, aby wygenerować `job-search/applications/<YYYY-MM-DD>-<firma>/cv.md` gotowe do przepuszczenia przez `scripts/render_cv.py`.

---

```text
Na podstawie WYŁĄCZNIE faktów z mojego `job-search/profile/master-cv.md` przygotuj spersonalizowane, 1-stronicowe (max 2-stronicowe) CV po angielsku pod poniższą ofertę pracy.

Twarde zasady:
1. **ZERO halucynacji:** nie dopisuj żadnej technologii, projektu, liczby, certyfikatu ani poziomu doświadczenia, którego nie ma w `master-cv.md`. Jeśli czegoś ważnego brakuje, wypisz to pod CV w sekcji „Braki do decyzji użytkownika”.
2. **Optymalizacja ATS:** w sekcjach Summary, Technical Skills i Experience użyj naturalnego słownictwa z ogłoszenia (tylko tam, gdzie odpowiada realnym faktom z `master-cv.md`), a mniej istotne technologie przesuń niżej lub pomiń.
3. **Układ pod `render_cv.py`:**
   - `# Imię Nazwisko`
   - Linia kontaktu pod H1
   - `## Summary`, `## Technical Skills`, `## Experience`, `## Education`, `## Languages`
   - `### Rola | Firma | Daty`
   - Konkretne punkty `- ...` w formacie Akcja + Kontekst + Efekt (bez pustych frazesów typu „Responsible for...”).
4. Zapisz wynik bezpośrednio do `job-search/applications/<folder>/cv.md` (lub zwróć czysty blok Markdown gotowy do zapisu).
```
