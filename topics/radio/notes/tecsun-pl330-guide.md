---
title: Tecsun PL-330 — instrukcja obsługi
topic: radio
tags:
  - radio
  - tecsun
  - pl-330
  - guide
updated: 2026-12-10
---

# Tecsun PL-330 — instrukcja obsługi w pigułce

Praktyczna ściągawka obsługi **Tecsun PL-330** — od konfiguracji pod Polskę po zapisywanie stacji, ETM+ i pracę w SSB/SYNC.

---

## 1. Ustawienia startowe (pod Polskę i Europę)

Najważniejsze opcje ustawia się na **wyłączonym radiu** (gdy na ekranie widać zegar):

1. **Krok strojenia MW (`9 kHz`):** wyłącz radio i przytrzymaj klawisz **`3`**, aż pojawi się **`9 kHz`** (Europa: `9 kHz`, Ameryka: `10 kHz`).
2. **Włączenie fal długich (LW – np. PR Jedynka `225 kHz`):** wyłącz radio i przytrzymaj klawisz **`2`**, aby ustawić **`ON`**.
3. **Zakres FM (`87.5–108 MHz`) i de-emfaza (`50 µs`):**
   * Przy wyłączonym radiu przytrzymaj **`1`**, aby ustawić **`87.5–108 MHz`** (lub `64–108 MHz`).
   * Włącz radio na paśmie **FM** i przytrzymaj **`4`**, aby ustawić **`50 µs`** (standard europejski; `75 µs` dla USA).
4. **Zegar (`TIME`):** przytrzymaj **`TIME`**, pokrętłem **`TUNING`** ustaw godzinę/minuty i zatwierdź **`TIME`** (zegar jest potrzebny m.in. do bloków godzinowych w `ETM+`).

---

## 2. Codzienna obsługa i strojenie

* **Zasilanie i głośność:** przycisk **`POWER`** włącza/wyłącza radio; dolne pokrętło **`VOLUME`** z prawej strony reguluje głośność.
* **Pasma:**
  * **`FM / ST.`** — pasmo FM (rozsuń antenę teleskopową). Krótkie naciśnięcie w trakcie słuchania przełącza Mono/Stereo (stereo na słuchawkach).
  * **`MW / LW`** — fale średnie i długie. Radio odbiera je wewnętrzną anteną ferrytową — nie musisz wysuwać teleskopu, ale warto obracać całym radiem dla lepszego sygnału.
  * **`<`** oraz **`>`** — pasma fal krótkich (**SW**), przeskok między pasmami metrowymi (rozsuń antenę teleskopową).
* **Tryb `VF` (strojenie) vs `VM` (pamięć):** przycisk **`VF / VM`** przełącza między ręcznym strojeniem a zapisanymi stacjami.
* **Wpisywanie częstotliwości z klawiatury (w trybie `VF`):**
  * FM: np. `984` $\rightarrow$ `98.4 MHz`
  * LW: np. `225` $\rightarrow$ `225 kHz`
  * SW: np. `7205` $\rightarrow$ `7205 kHz`
* **Szybkość pokrętła (`STEP`):** krótkie naciśnięcie **`STEP`** w trybie `VF` zmienia krok strojenia pokrętłem **`TUNING`**.
* **Blokada klawiszy:** przytrzymaj **`STEP`** (symbol kłódki), aby zablokować/odblokować przyciski.
* **Parametry sygnału (`DISPLAY`):** krótkie naciśnięcia zmieniają podgląd w rogu ekranu (zegar, siła sygnału `dBu`, odstęp od szumu `SNR`).

---

## 3. Zapisywanie stacji (`VM` i `ETM+`)

### Stała pamięć (`VM`)
* **Ręcznie:** w trybie `VF` ustaw stację $\rightarrow$ naciśnij **`M`** $\rightarrow$ (opcjonalnie wybierz komórkę pokrętłem `TUNING`) $\rightarrow$ naciśnij **`M`** ponownie.
* **Automatycznie (ATS):** na wybranym paśmie przytrzymaj przycisk pasma (`FM/ST.`, `MW/LW` lub `<`/`>`), aby przeskanować zakres i zapisać stacje.
* **Kasowanie:** w trybie `VM` przejdź na stację $\rightarrow$ przytrzymaj **`DELETE`**, aż zamiga `dEL` $\rightarrow$ naciśnij **`DELETE`** ponownie.
* **Kasowanie całej pamięci:** wyłącz radio $\rightarrow$ przytrzymaj **`DELETE`**, aż zamiga `dEL ALL` $\rightarrow$ naciśnij krótko **`POWER`**.

### Tryb `ETM` / `ETM+` (tymczasowa lista, idealna na SW i wyjazdy)
`ETM` nie nadpisuje stałej pamięci `VM`. Na falach krótkich **ETM+** zapisuje stacje powiązane z aktualną porą dnia.
1. Naciśnij krótko **`ETM`** (na ekranie pojawi się `ETM`).
2. **Przytrzymaj `ETM`**, aby radio przeskanowało pasmo.
3. Po skanowaniu kręć pokrętłem **`TUNING`** po znalezionych stacjach.
4. Wyjście: naciśnij **`ETM`** lub **`VF / VM`**.

---

## 4. Funkcje zaawansowane (SW, SSB, SYNC)

* **`AM BW` (szerokość filtru na LW/MW/SW):** przełącza filtry (np. `2.5`, `3.5`, `5.0`, `9.0 kHz`). Węższy filtr wycina zakłócenia sąsiednich stacji, szerszy daje czystszy dźwięk na silnych stacjach.
* **`LSB` / `USB` (emisje jednowstęgowe SSB):**
  * Pasma amatorskie poniżej `10 MHz` (np. 80m, 40m) używają zwykle **`LSB`**, a powyżej `10 MHz` (np. 20m) oraz stacje użytkowe — **`USB`**.
  * Ponowne krótkie naciśnięcie w trybie SSB pozwala bardzo precyzyjnie dostroić głos co `10 Hz` pokrętłem `TUNING`.
* **`SYNC` (detekcja synchroniczna):** pomaga ustabilizować odbiór przy falowaniu sygnału (*fading*) lub zakłóceniach z boku. Naciśnij/przytrzymaj **`SYNC`** na stacji AM i przetestuj górną vs dolną wstęgę.

---

## 5. Przydatne skróty

* **Przełączanie anteny na MW/LW:** przy włączonym radiu przytrzymaj **`MW / LW`** — przełącza między wewnętrzną anteną ferrytową (`CH-A`) a gniazdem zewnętrznym / teleskopem (`CH-5`).
* **Wersja firmware:** przy wyłączonym radiu przytrzymaj **`VF / VM`** (wersja pojawia się w prawym górnym rogu).
* **Limit maksymalnej głośności:** przytrzymaj **`7`**, ustaw limit pokrętłem `VOLUME` i potwierdź **`7`**.
