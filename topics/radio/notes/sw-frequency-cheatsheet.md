---
title: Ściągawka pasm fal krótkich (HF) — AM vs SSB i służby
topic: radio
tags:
  - radio
  - hf
  - cheatsheet
  - broadcast
  - ham-radio
  - ssb
  - tecsun-pl330
updated: 2026-12-24
---

# Ściągawka pasm fal krótkich (`HF`, `3–30 MHz`)

Praktyczna ściągawka dla **Europy (Region 1 ITU)** pod nasłuch na **Tecsun PL-330**: konkretne zakresy `kHz`, godziny i pory roku (czas lokalny `CET`/`CEST` w Polsce) oraz czego można się na każdym paśmie spodziewać.

* **Jak działają modulacje (`AM`, `LSB`/`USB`, `CW`):** [Modulacje radiowe](radio-modulations.md)
* **Oś częstotliwości `HF`, klawisze `<`/`>` w PL-330 oraz pułapki `7200 kHz` i `15 m`:** [Podstawy częstotliwości](radio-frequencies-basics.md) (sekcje 5 i 6)
* **Wpływ pory dnia, cyklu słonecznego (`SFI`/`Kp`) i zwykłej pogody:** [Propagacja i skywave](radio-wave-propagation-and-skywave.md) (sekcje 2 i 4)
* **Dobór anteny (np. `5 m` drutu):** [Anteny DIY do Tecsun PL-330](../labs/diy-antennas-pl330/README.md) · [Podstawy teorii anten](radio-antennas.md)

---

## Mapa widma fal krótkich

![Mapa pasm fal krótkich (HF, 3–30 MHz) — Europa (Region 1 ITU)](../resources/sw-spectrum-cheatsheet.svg)

---

## Złota zasada w jednym miejscu

* **Radiofonia (muzyka, wiadomości):** **`AM`**
* **Krótkofalowcy (`SSB`):** poniżej `10 MHz` → **`LSB`** *(wyjątek: `60 m` → **`USB`**)* · powyżej `10 MHz` → **`USB`**
* **Służby (lotnictwo, `VOLMET`, `CB DX`):** **`USB`**

> [!TIP] Dwa skróty do zapamiętania
> Na PL-330 włączenie `SSB` nie blokuje stacji `AM` (usłyszysz je z piskiem do czasu strojenia na *zero-beat*). Szczegóły granic `7200 kHz` (`40 m` vs `41 m`, w USA `LSB` do `7300 kHz`) i podwójnego `15 m` są w [Podstawach częstotliwości](radio-frequencies-basics.md) (sekcja 6).

---

## 1. Pasma radiofoniczne (`AM` — rozgłośnie międzynarodowe)

| Pasmo | <span style="white-space:nowrap">Zakres (kHz)</span> | <span style="white-space:nowrap">Godziny i pora roku</span> | Czego się spodziewać (stacje, skąd, zastosowanie) |
| :--- | :--- | :--- | :--- |
| **`75 m`** | <span style="white-space:nowrap"><code>3950‑4000</code></span> | <span style="white-space:nowrap"><strong>Zima / jesień</strong><br>17:00‑07:00<br><strong>Lato</strong><br>22:00‑04:00</span> | Wąskie pasmo regionalne dla Europy. Niewiele stacji — pojedyncze rozgłośnie z Europy Zachodniej i okolic oraz stacje hobbystyczne; latem przeszkadzają trzaski burzowe. |
| **`60 m`** | <span style="white-space:nowrap"><code>4750‑5060</code></span> | <span style="white-space:nowrap"><strong>Zima / jesień</strong><br>17:00‑07:00<br><strong>Lato</strong><br>22:00‑05:00</span> | Historycznie tzw. pasmo tropikalne (duże kraje równikowe). W Europie słychać małe niezależne stacje muzyczne/hobbystyczne, a przy cichej nocy dalekie stacje z Afryki, Azji Płd. i Ameryki Płd. Na górze zakresu (`4996` / `5000 kHz`) pracują wzorce czasu. |
| **`49 m`** | <span style="white-space:nowrap"><code>5900‑6200</code></span> | <span style="white-space:nowrap"><strong>Jesień–wiosna</strong><br>15:30‑09:00<br><strong>Lato</strong><br>21:00‑05:00</span> | Klasyczne, bardzo bogate pasmo wieczorne i nocne. Rozgłośnie publiczne i muzyczne z Europy (Niemcy, Rumunia, Francja, Turcja, Włochy, mniejsze stacje prywatne), Bliskiego Wschodu, Chin (`CRI`) i Rosji/Azji; późną nocą i nad ranem docierają stacje z Ameryki Płn./Płd. (USA, Brazylia). |
| **`41 m`** | <span style="white-space:nowrap"><code>7200‑7450</code></span> | <span style="white-space:nowrap"><strong>Jesień–wiosna</strong><br>16:00‑09:00<br><strong>Lato</strong><br>21:00‑06:00</span> | Bardzo głośne pasmo międzynarodowe, stykające się z amatorskim `40 m` (`7200 kHz`). Silne nadajniki z Europy, Bliskiego Wschodu, Chin, Indii, Korei, Tajlandii, Turcji i Kuby; na `7200–7300 kHz` wieczorem słychać też amerykańskich krótkofalowców (`LSB`). |
| **`31 m`** | <span style="white-space:nowrap"><code>9400‑9900</code></span> | <span style="white-space:nowrap"><strong>Zima</strong><br>10:00‑23:00<br><strong>Lato</strong><br>16:00‑03:00<br><strong>Najlepsze</strong><br>cały rok</span> | Najbardziej uniwersalne pasmo „na każdą porę” i świetny punkt startowy. Ogromny przekrój świata: Europa (Rumunia, Niemcy, Hiszpania, Francja, Turcja), Chiny, Japonia, Korea, Indie, Iran, Arabia Saudyjska, Afryka, Kuba, USA i Kanada. |
| **`25 m`** | <span style="white-space:nowrap"><code>11600‑12100</code></span> | <span style="white-space:nowrap"><strong>Zima</strong><br>09:00‑17:00<br><strong>Lato</strong><br>08:00‑22:00<br><strong>Najlepsze</strong><br>cały rok</span> | Główne pasmo dzienne i popołudniowe. Rozgłośnie z Europy nadające w świat, Bliski Wschód, Afryka oraz Azja Południowa i Wschodnia (Chiny, Indie, Wietnam, Filipiny); po południu i wieczorem także Ameryka Płn. i Płd. (USA, Brazylia, Kuba). |
| **`22 m`** | <span style="white-space:nowrap"><code>13570‑13870</code></span> | <span style="white-space:nowrap"><strong>Zima</strong><br>10:00‑16:00<br><strong>Lato</strong><br>08:00‑21:00<br><strong>Najlepsze</strong><br>wiosna–jesień</span> | Wyraźnie dzienne pasmo dalekiego zasięgu (lubi wyższe `SFI`). Dominują serwisy zagraniczne z Azji (Chiny, Indie, Korea, Tajlandia), Bliskiego Wschodu, Afryki oraz europejskie/amerykańskie przekaźniki kierowane na inne kontynenty. |
| **`19 m`** | <span style="white-space:nowrap"><code>15100‑15800</code></span> | <span style="white-space:nowrap"><strong>Zima</strong><br>10:00‑16:00<br><strong>Lato</strong><br>09:00‑21:00<br><strong>Najlepsze</strong><br>wiosna–jesień</span> | Jedno z najlepszych pasm dziennych — czystszy odbiór i niższy szum tła niż na pasmach nocnych. Bardzo dalekie stacje z Chin, Japonii, Indii, Tajlandii, Iranu, Afryki i obu Ameryk (USA, Kuba, Brazylia). |
| **`16 m`** | <span style="white-space:nowrap"><code>17480‑17900</code></span> | <span style="white-space:nowrap"><strong>Zima</strong><br>10:00‑15:30<br><strong>Lato</strong><br>10:00‑20:00<br><strong>Najlepsze</strong><br>wiosna–jesień</span> | Wysokie pasmo dzienne na długie skoki jonosferyczne (wymaga dobrego `SFI`). Mniejszy tłok niż na `19 m`; słychać silne międzynarodowe serwisy z Azji, Afryki, Bliskiego Wschodu, Europy i USA. |
| **`15 m`** | <span style="white-space:nowrap"><code>18900‑19020</code></span> | <span style="white-space:nowrap"><strong>Maksimum Słońca</strong><br>10:00‑17:00</span> | Bardzo wąskie i niszowe pasmo rozgłośniowe (nie mylić z amatorskim `15 m` na `21 MHz`). Przez większość czasu niemal puste; czasem pojedyncze testy lub cyfrowe emisje `DRM`. |
| **`13 m`** | <span style="white-space:nowrap"><code>21450‑21850</code></span> | <span style="white-space:nowrap"><strong>Zima</strong><br>11:00‑15:00<br><strong>Lato</strong><br>10:00‑19:00<br><strong>Najlepsze</strong><br>równonoc / max</span> | Wysokie pasmo dzienne mocno zależne od aktywności Słońca (w minimum często puste). Dalekie stacje z Afryki, Bliskiego Wschodu, Azji i obu Ameryk. Styka się z krótkofalarskim `15 m` na `21450 kHz`. |
| **`11 m`** | <span style="white-space:nowrap"><code>25670‑26100</code></span> | <span style="white-space:nowrap"><strong>Wysokie SFI</strong><br>11:00‑16:00</span> | Najwyższe pasmo radiofoniczne KF (tuż pod pasmem `CB`). W minimum słonecznym martwe; w szczycie cyklu pojedyncze silne nadajniki międzynarodowe i transmisje `DRM`. |

---

## 2. Pasma krótkofalarskie (wycinki głosowe `SSB`)

Poniżej wyłącznie konkretne zakresy głosowe i okna czasowe pod nasłuch (poniżej zakresu `SSB` pracują `CW` i emisje cyfrowe typu `FT8`: `3573`, `7074`, `14074 kHz`). Przydomki pasm i porównanie z `VHF`/`UHF` znajdziesz w [Podstawach częstotliwości](radio-frequencies-basics.md) (sekcja 5).

| Pasmo | <span style="white-space:nowrap">Całe pasmo (kHz)</span> | <span style="white-space:nowrap">Głos SSB (kHz)</span> | Tryb | <span style="white-space:nowrap">Godziny i pora roku</span> | Na co polować i jak wypada `5 m` drutu |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`160 m`** | <span style="white-space:nowrap"><code>1810‑2000</code></span> | <span style="white-space:nowrap"><code>1840‑2000</code></span> | **`LSB`** | <span style="white-space:nowrap"><strong>Zima (noc)</strong><br>18:00‑07:00<br><strong>Lato</strong><br>krótko (szumy)</span> | Polska i Europa (rzadziej USA/Japonia). Na `5 m` drutu trudne, szczególnie w mieście. |
| **`80 m`** | <span style="white-space:nowrap"><code>3500‑3800</code></span> | <span style="white-space:nowrap"><code>3600‑3800</code></span> | **`LSB`** | <span style="white-space:nowrap"><strong>Jesień–zima</strong><br>16:00‑08:30<br><strong>Lato</strong><br>21:30‑05:00</span> | Okolice **`3700–3750 kHz`** wieczorami to niemal gwarancja polskich rozmów; grupy lokalne i sieci kryzysowe. |
| **`60 m`** | <span style="white-space:nowrap"><code>5351,5‑5366,5</code></span> | <span style="white-space:nowrap"><code>5354‑5366</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Zima / równonoc</strong><br>17:00‑08:00<br><strong>Lato</strong><br>21:00‑05:00</span> | Wyjątek **`USB` poniżej `10 MHz`**. Małe moce (np. `15 W EIRP`); spokojne łączności europejskie. |
| **`40 m`** | <span style="white-space:nowrap"><code>7000‑7200</code></span> | <span style="white-space:nowrap"><code>7050‑7200</code></span> | **`LSB`** | <span style="white-space:nowrap"><strong>Cały rok</strong><br>24/7<br><strong>DX</strong><br>noc / zima</span> | W dzień Polska i Europa (`300–1500 km`), nocą cała Europa, Afryka, Azja i obie Ameryki. Prawie zawsze „żyje”. |
| **`30 m`** | <span style="white-space:nowrap"><code>10100‑10150</code></span> | *brak głosu* | `CW` / cyfra | <span style="white-space:nowrap"><strong>Cały rok</strong><br>dzień i wieczór</span> | Brak `SSB` i zawodów — wyłącznie telegrafia (`CW`) i emisje cyfrowe (`FT8`, `RTTY`). |
| **`20 m`** | <span style="white-space:nowrap"><code>14000‑14350</code></span> | <span style="white-space:nowrap"><code>14100‑14350</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Zima</strong><br>08:30‑17:30<br><strong>Lato</strong><br>06:00‑23:30</span> | Największy ruch DX: Europa, USA/Kanada, Japonia, Ameryka Płd., Afryka, Australia, ekspedycje DX i zawody. |
| **`17 m`** | <span style="white-space:nowrap"><code>18068‑18168</code></span> | <span style="white-space:nowrap"><code>18110‑18168</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Zima</strong><br>09:30‑16:00<br><strong>Lato</strong><br>08:00‑21:00</span> | Spokojniejsza alternatywa dla `20 m` (brak dużych zawodów), dalekie rozmowy z całego świata. |
| **`15 m`** | <span style="white-space:nowrap"><code>21000‑21450</code></span> | <span style="white-space:nowrap"><code>21150‑21450</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Zima</strong><br>10:00‑15:30<br><strong>Lato</strong><br>09:00‑20:00<br><strong>Najlepsze</strong><br>wyższe SFI</span> | Azja, obie Ameryki, Afryka, Oceania. Antena `5 m` to tu już ok. $\frac{1}{3}$ fali — zaczyna działać bardzo sprawnie. |
| **`12 m`** | <span style="white-space:nowrap"><code>24890‑24990</code></span> | <span style="white-space:nowrap"><code>24930‑24990</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Równonoc / max</strong><br>10:30‑16:00<br><strong>Lato</strong><br>dłużej w dzień</span> | Ciche tło i dalekie DX przy dobrym `SFI`; w minimum słonecznym zazwyczaj puste. |
| **`10 m`** | <span style="white-space:nowrap"><code>28000‑29700</code></span> | <span style="white-space:nowrap"><code>28300‑29100</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Max Słońca</strong><br>10:30‑16:00<br><strong>Lato</strong><br>09:00‑20:00</span> | Globalne DX na małych mocach (`QRP`, mobilne). Drut `5 m` ma tu niemal idealne $\lambda/2$. Brak `FM` na `HF` w PL-330 (`29520–29700`). |

---

## 3. Służby i ciekawe sygnały nasłuchowe

| Sygnał / służba | <span style="white-space:nowrap">Częstotliwość (kHz)</span> | Tryb | <span style="white-space:nowrap">Godziny i pora roku</span> | Czego się spodziewać |
| :--- | :--- | :--- | :--- | :--- |
| **Shannon `VOLMET`** | <span style="white-space:nowrap"><code>3413</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Noc</strong><br>jesień–zima</span> | Komunikaty pogodowe `METAR` dla lotnictwa z Irlandii — świetny test anteny. |
| **Shannon `VOLMET`** | <span style="white-space:nowrap"><code>5505</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Wieczór / 24h</strong><br>cały rok</span> | Najłatwiejsza do złapania w Polsce częstotliwość `VOLMET` (głos ciągły). |
| **Shannon `VOLMET`** | <span style="white-space:nowrap"><code>8957</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Dzień / wieczór</strong><br>cały rok</span> | Dobrze słyszalna w ciągu dnia i po południu; prognozy lotnicze dla Europy i Atlantyku. |
| **Shannon `VOLMET`** | <span style="white-space:nowrap"><code>13264</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Dzień</strong><br>wiosna–lato</span> | Dzienna częstotliwość `VOLMET` z Irlandii — bardzo dobra przy wyższym `SFI`. |
| **Lotnictwo transatlantyckie** | <span style="white-space:nowrap"><code>5616</code>, <code>5649</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Wieczór / noc</strong><br>cały rok</span> | Korespondencja pilotów samolotów z kontrolą nad Atlantykiem (Shannon / Gander). |
| **Lotnictwo transatlantyckie** | <span style="white-space:nowrap"><code>8864</code>, <code>8879</code>, <code>8906</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Dzień / wieczór</strong><br>cały rok</span> | Ruch nad Północnym Atlantykiem (często słyszalne meldunki pozycyjne). |
| **Lotnictwo transatlantyckie** | <span style="white-space:nowrap"><code>11279</code>, <code>11309</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Dzień</strong><br>cały rok</span> | Transatlantyckie łączności dzienne. |
| **Lotnictwo transatlantyckie** | <span style="white-space:nowrap"><code>13291</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Dzień</strong><br>wyższe SFI</span> | Dzienna częstotliwość oceaniczna (częściej przy lepszych warunkach słonecznych). |
| **CB Radio DX** | <span style="white-space:nowrap"><code>27555</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Dzień</strong><br>max SFI / lato</span> | Nieoficjalny międzynarodowy kanał wywoławczy DX — rozmowy z całej Europy i świata (latem też *E-skip*). |
| **CB kanał 19 (PL)** | <span style="white-space:nowrap"><code>27180</code></span> | **`AM`** | <span style="white-space:nowrap"><strong>Całą dobę</strong><br>lokalnie</span> | Krajowy kanał drogowy (kierowcy w pobliżu). |
| **Wzorce czasu** | <span style="white-space:nowrap"><code>4996</code> / <code>5000</code></span> | `AM` / `USB` | <span style="white-space:nowrap"><strong>Wieczór / noc</strong><br>cały rok</span> | Rosyjski `RWM` (`4996`) i `WWV`/`BPM` (`5000`) — tykanie co sekundę, test czułości i dokładności strojenia. |
| **Wzorce czasu** | <span style="white-space:nowrap"><code>9996</code> / <code>10000</code></span> | `AM` / `USB` | <span style="white-space:nowrap"><strong>Cały dzień</strong><br>cały rok</span> | Przejściowa częstotliwość wzorców czasu (`RWM`, `WWV`/`WWVH`, `BPM`). |
| **Wzorce czasu** | <span style="white-space:nowrap"><code>14996</code> / <code>15000</code></span> | `AM` / `USB` | <span style="white-space:nowrap"><strong>Dzień</strong><br>wyższe SFI</span> | Wyższa częstotliwość dzienna wzorców czasu. |
| **„The Buzzer” (`UVB-76`)** | <span style="white-space:nowrap"><code>4625</code></span> | **`USB`** | <span style="white-space:nowrap"><strong>Wieczór / noc</strong><br>jesień–zima</span> | Monotonne rosyjskie brzęczenie (sporadycznie komunikaty głosowe). |

---

## Szybki start

* **W dzień:** radio (`AM`) → **`31 m`**, **`25 m`**, **`19 m`**, **`16 m`** · łączności (`SSB`) → **`20 m`** (`14100–14350`, **`USB`**), **`40 m`** (`7050–7200`, **`LSB`**), **`VOLMET`** `8957` / `13264` **`USB`**.
* **Po zmroku:** radio (`AM`) → **`49 m`**, **`41 m`**, **`31 m`** · łączności (`SSB`) → **`80 m`** (`3600–3800`, **`LSB`**, Polacy ok. `3700–3750`), **`40 m`** (`7050–7200`, **`LSB`**), **`VOLMET`** `3413` / `5505` **`USB`**.
* **Dlaczego dane pasmo dziś „nie idzie”?** Zobacz [Propagacja i skywave](radio-wave-propagation-and-skywave.md) (warstwa `D`, `SFI`, `Kp`, „pory roku słonecznego” i wpływ zwykłej pogody).
