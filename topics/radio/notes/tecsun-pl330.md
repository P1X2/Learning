---
title: Tecsun PL-330 — przewodnik krok po kroku
topic: radio
tags:
  - radio
  - tecsun
  - pl-330
  - guide
updated: 2026-12-14
---

# Tecsun PL-330 — przewodnik krok po kroku

Roboczy, rozbudowywany przewodnik po obsłudze **Tecsun PL-330** wraz z teorią krótkofalarską stojącą za poszczególnymi funkcjami.

---

## 1. Ustawienia startowe pod Polskę i Europę

Najważniejsze opcje ustawia się na **wyłączonym radiu** (gdy na ekranie widać tylko zegar):

1. **Klawisz `1` (przytrzymaj):** ustaw zakres FM na **`87.5–108 MHz`** (`76–108` = Japonia, `64–108` = stare pasmo OIRT).
2. **Klawisz `2` (przytrzymaj):** włącz fale długie **`LW ON`** (umożliwia odbiór m.in. PR1 `225 kHz`).
3. **Klawisz `3` (przytrzymaj):** ustaw europejski skok fal średnich **`9 kHz`** (`10 kHz` = Ameryki).
4. **Klawisz `4` na włączonym radiu w paśmie FM (przytrzymaj):** ustaw europejską de-emfazę **`50 µs`** (`75 µs` = USA) — wyrównuje wysokie tony i redukuje szum.

### Ustawienie zegara (`TIME`)
1. Przytrzymaj **`TIME`**, aż zaczną migać cyfry (format 24h).
2. Wpisz bezpośrednio **4 cyfry z klawiatury** (np. `2330`) albo ustaw pokrętłami `TUNING` / `VOLUME`.
3. Zatwierdź krótkim kliknięciem **`TIME`**.

*(Poprawny zegar jest wymagany dla bloków godzinowych funkcji `ETM+`.)*

---

## 2. Podstawy obsługi, pasma i `VF / VM`

* **`POWER`:** włączanie / wyłączanie.
* **Pokrętła po prawej:** górne **`TUNING`** (strojenie / przegląd pamięci), dolne **`VOLUME`** (głośność).
* **Pasma i używana antena:**
  * **`FM / ST.`:** pasmo VHF `87,5–108 MHz` — rozsuń teleskop (`~49 cm` po rozłożeniu, `~10,3 cm` złożony); krótkie kliknięcie przełącza Mono/Stereo (stereo działa na słuchawkach).
  * **`MW / LW`:** fale średnie i długie — teleskop złożony (domyślny tryb **`CH-A`** korzysta z wewnętrznej anteny ferrytowej; przytrzymanie **`3`** na włączonym radiu w `LW`/`MW` przełącza na **`CH-5`** — na ekranie LCD wygląda identycznie jak **`CH-S`** — czyli teleskop i gniazdo `3,5 mm`).
  * **`<` i `>`:** przeskakiwanie między **pasmami metrowymi** na falach krótkich (`SW`: `1,7–30 MHz`, rozsuń teleskop). W trybie `AM` przeskakuje pasma rozgłośniowe (`49 m`, `41 m`, `31 m`...), a w `SSB` pasma krótkofalarskie (`80 m`, `40 m`, `20 m`...).
* **Gniazdo anteny zewnętrznej (`3,5 mm`) i BHP:**
  * Pinout wtyku: **`Tip`** = żyła sygnałowa anteny, **`Sleeve`** = masa (wtyk stereo `TRS`: **`Ring`** zostawić niepodłączony; najbezpieczniejszy wtyk mono `TS`).
  * **Przed burzą** i gdy nie używasz radia, **wypinaj zewnętrzną antenę** (ochrona wejścia DSP przed ładunkami elektrostatycznymi).
  * Praktyczne konstrukcje DIY pod PL-330: [Lab — Anteny DIY do Tecsun PL-330](../labs/diy-antennas-pl330/README.md).

### `VF` vs `VM` (przycisk `VF / VM`)
* **`VF` (*View Frequency*, odpowiednik `VFO`):** tryb ręcznego strojenia częstotliwości.
  * Pokrętło `TUNING` zmienia częstotliwość; klawiatura numeryczna wpisuje częstotliwość bezpośrednio (np. `984` $\rightarrow$ `98.4 MHz`, `225` $\rightarrow$ `225 kHz`).
  * Po wejściu w `VF` częstotliwość mignie `2×`; **przytrzymanie `VF/VM`** w trybie `VF` uruchamia automatyczne skanowanie pasma.
* **`VM` (*View Memory*):** tryb przeglądania zapisanych stacji (numer komórki mignie `3×`).
* *Wskazówka:* jeśli radio nie przyjmuje częstotliwości z klawiatury, prawdopodobnie jesteś w `VM` lub `ETM` — kliknij raz `VF/VM`, aby wrócić do `VF`.

### Przycisk `STEP` i blokada klawiszy
* **Krótkie kliknięcie `STEP` (w `VF`):** zmienia krok strojenia:
  * na `LW`/`MW`: **`9 kHz`** $\leftrightarrow$ **`1 kHz`**,
  * na `SW` (AM): **`5 kHz`** (standardowy odstęp rozgłośni międzynarodowych) $\leftrightarrow$ **`1 kHz`** (w `SSB`: `10 Hz` $\leftrightarrow$ `1 kHz`).
* **Przytrzymanie `STEP`:** włącza/wyłącza blokadę klawiszy (ikona kłódki/kluczyka).

---

## 3. Systemy pamięci: `VM` vs `ETM+`

### Stała pamięć (`VM`) — łącznie `850` komórek
Przeznaczona na ulubione, stałe stacje:
* **Podział pojemności:** `FM: 100` · `LW: 100` · `MW: 150` · `SW: 300` · `SSB: 100` · `SYNC: 100`.
* **Ręczny zapis:** w `VF` ustaw stację $\rightarrow$ kliknij **`M`** $\rightarrow$ (opcjonalnie wybierz komórkę pokrętłem `TUNING`) $\rightarrow$ kliknij **`M`** ponownie.
* **Automatyczny zapis (`ATS`):** przytrzymaj przycisk pasma (`FM/ST.`, `MW/LW` lub `<`/`>`).
* **Kasowanie jednej stacji:** w `VM` przejdź na stację $\rightarrow$ przytrzymaj **`DELETE` (`←`)**, aż zamiga `dEL` $\rightarrow$ kliknij **`DELETE` (`←`)** ponownie w ciągu ~3 s.

### Tymczasowa pamięć podróżna (`ETM` / `ETM+` — *Easy / Enhanced Tuning Mode*)
Przeznaczona głównie na fale krótkie i wyjazdy — nie nadpisuje stałej pamięci `VM` i dopasowuje się do zmian propagacji w ciągu doby:
* **Podział na bloki czasowe:**
  * **`FM`:** `1` wspólny bank.
  * **`LW` / `MW`:** `6` bloków po 4 godziny (`02–05`, `06–09`, `10–13`, `14–17`, `18–21`, `22–01`).
  * **`SW`:** `24` bloki godzinowe (`E00`–`E23`, po jednym na każdą godzinę doby).
* **Skanowanie w `ETM`:** kliknij krótko **`ETM`** (pojawi się napis `ETM`), następnie **przytrzymaj `ETM`**, aż radio przeskanuje pasmo. Nowy skan nadpisuje poprzednią listę w danym banku. Wyjście: kliknij `ETM` lub `VF/VM`.
* **Usuwanie pojedynczej stacji z `ETM`:** w trybie `ETM` najedź na stację $\rightarrow$ przytrzymaj **`DELETE` (`←`)** do napisu `dEL` $\rightarrow$ potwierdź krótkim **`DELETE` (`←`)** w ciągu ~3 s.
* **Czyszczenie CAŁEJ pamięci (`ETM` + `VM` naraz):** **wyłącz** radio $\rightarrow$ przytrzymaj **`DELETE` (`←`)** do migającego `dEL ALL` $\rightarrow$ w ciągu ~3 s kliknij krótko **`POWER`**.

---

## 4. Odczyt parametrów sygnału (`DISPLAY`: `dBu` i `SNR`)

Krótkie klikanie **`DISPLAY`** przełącza prawy górny róg ekranu m.in. na miernik sygnału **`dBu` / `SNR`**:
* **`dBu` (skrót ekranowy od `dBµV`):** łączna siła sygnału na antenie (stacja + szum razem) względem `1 µV`.
* **`SNR` (w `dB`):** odstęp samej stacji od szumu tła — najważniejszy wskaźnik czystości odbioru.
* Szczegółowe wyjaśnienie skali decybelowej i konkretnych progów: [Decybele (`dB`), `dBu` (`dBµV`) i `SNR`](radio-decibels-and-snr.md).
