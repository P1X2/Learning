---
title: Podstawy częstotliwości radiowych, DX i skok fal średnich
topic: radio
tags:
  - radio
  - frequencies
  - dx
  - mw
  - ham-radio
updated: 2026-12-11
---

# Podstawy częstotliwości radiowych, DX i skok fal średnich

Wprowadzenie do widma radiowego na świecie, pojęcia **DX** oraz różnic w odstępach kanałowych fal średnich (`9 kHz` vs `10 kHz`).

---

## 1. Częstotliwość a długość fali

Wszystkie fale radiowe to fale elektromagnetyczne różniące się częstotliwością (w `kHz`, `MHz`, `GHz`). Zależność między częstotliwością a długością fali ($\lambda$):

$$\lambda\text{ [m]} \approx \frac{300}{f\text{ [MHz]}}$$

Im **wyższa** częstotliwość, tym **krótsza** fala i mniejsza potrzebna antena (np. przy `100 MHz` w FM fala ma ok. `3 m`, więc ćwierćfalowy teleskop ma ok. `75 cm`; przy `2,4 GHz` w Wi-Fi fala ma `12,5 cm`).

---

## 2. Podział pasm na świecie (standard ITU)

Międzynarodowy Związek Telekomunikacyjny (**ITU**) dzieli widmo co dekadę długości fali:

| Pasmo | Częstotliwość | Długość fali | Propagacja (jak się rozchodzi) | Typowe zastosowania |
| :--- | :--- | :--- | :--- | :--- |
| **VLF** | `3 – 30 kHz` | `100 – 10 km` | Przenika pod wodę | Okręty podwodne, sygnały czasu |
| **LF** *(fale długie)* | `30 – 300 kHz` | `10 – 1 km` | Fala przyziemna (setki–tysiące km) | Radiofonia w Europie/Azji (np. PR1 `225 kHz`), NDB, zegary DCF77 (`77,5 kHz`) |
| **MF** *(fale średnie)* | `300 kHz – 3 MHz` | `1 km – 100 m` | W dzień przyziemnie, **w nocy odbija się od jonosfery** | Radio AM (`522–1620 kHz` w Europie, `520–1710 kHz` w USA), łączność morska |
| **HF** *(fale krótkie, KF)* | `3 – 30 MHz` | `100 – 10 m` | **Odbija się od jonosfery** (zasięg globalny) | Rozgłośnie międzynarodowe, krótkofalowcy (DX), lotnictwo/statki nad oceanami |
| **VHF** *(ultrakrótkie)* | `30 – 300 MHz` | `10 – 1 m` | Głównie **w linii wzroku** (dziesiątki km) | FM (`87,5–108 MHz`), lotnictwo (`108–137 MHz`), służby/PKP/SAR (`148–174 MHz`), DAB+ |
| **UHF** | `300 MHz – 3 GHz` | `1 m – 10 cm` | Linia wzroku + penetracja budynków | PMR (`446 MHz`), DVB-T, TETRA, sieci komórkowe, GPS (`~1,5 GHz`), Wi-Fi/BT (`2,4 GHz`) |
| **SHF** | `3 – 30 GHz` | `10 – 1 cm` | Wyłącznie widoczność optyczna | Wi-Fi `5/6 GHz`, TV satelitarna, Starlink, radary |

### Kluczowe zależności

* **Niskie pasma (`LF` / `MF` / `HF`):** duży zasięg, ale mała szerokość pasma (mniej miejsca i niższa jakość audio).
* **Wysokie pasma (`VHF` / `UHF` / `SHF`):** krótki zasięg, ale ogromna pojemność na dane i wiele kanałów.
* **3 regiony ITU:** Region 1 (Europa, Afryka, Bliski Wschód, część Azji), Region 2 (Ameryki), Region 3 (Azja i Pacyfik) — stąd lokalne różnice m.in. w granicach FM czy kroku fal średnich.

---

## 3. Czym jest DX i DXing?

**DX** to skrót z czasów telegrafii oznaczający **dużą odległość / daleką stację** (*distance*). **DXing** to hobby polegające na odbieraniu lub nawiązywaniu łączności z bardzo odległymi stacjami:

* **Broadcast DX / SWL:** nasłuch odległych rozgłośni (np. nocne stacje AM z innych krajów/kontynentów, fale krótkie, okazjonalnie dalekie stacje FM przy sprzyjającej propagacji).
* **Ham DX (krótkofalarstwo):** dwustronne łączności między radioamatorami z odległych krajów i kontynentów.

---

## 4. Skok fal średnich (`9 kHz` vs `10 kHz`)

„Skok” (odstęp międzykanałowy) określa, co ile kiloherców stoją kanały stacji AM na falach średnich (MW):

* **Europa, Afryka, Azja, Australia:** skok **`9 kHz`** (kanały będące wielokrotnością `9`, np. `531`, `540`, `549`, `558` ... `1620 kHz`) — pozwala zmieścić więcej stacji w jednym paśmie.
* **Ameryka Północna i Południowa:** skok **`10 kHz`** (kanały kończące się na `0`, np. `530`, `540`, `550` ... `1710 kHz`).

### W praktyce

* W Europie ustaw radio na **`9 kHz`**, inaczej (przy `10 kHz`) będziesz przeskakiwać przez środek stacji (np. z `540` na `550`, omijając `549 kHz`).
* Krok **`10 kHz`** (lub drobne strojenie co `1 kHz`) przydaje się w Polsce podczas nocnego **transatlantyckiego DX**, gdy polujesz na stacje ze wschodniego wybrzeża USA/Kanady.

---

## 5. Główne pasma krótkofalarskie (od `160 m` do `70 cm`)

*Uzupełnienie na podstawie materiału [Ham Radio DX — Every Major Ham Radio Band Explained](https://www.youtube.com/watch?v=jULGnZnElJY), z podanymi dokładnymi zakresami obowiązującymi w Polsce (**IARU Region 1**).*

> [!NOTE]
> W amerykańskich i australijskich materiałach na YouTube często podaje się szersze zakresy (Region 2/3 ITU, np. `40 m` do `7,3 MHz`, `2 m` do `148 MHz`, `70 cm` do `450 MHz` i wywołanie `146,520` / `446,000 MHz`). W Polsce (Region 1) pasma są nieco węższe — a `446 MHz` to nielicencjonowane krótkofalówki **PMR446**, a nie pasmo amatorskie.

### Pasma `HF` (fale krótkie — zasięg regionalny i globalny przez skywave)

Wszystkie poniższe pasma `HF` możesz odbierać na **Tecsun PL-330** (w trybie **`SSB`** — poniżej `10 MHz` zwykle `LSB`, powyżej `10 MHz` `USB` — lub w `CW`).

| Pasmo | Zakres w Polsce (IARU R1) | Rola i przydomek | Kiedy i jak działa najlepiej |
| :--- | :--- | :--- | :--- |
| **`160 m`** | `1,810 – 2,000 MHz` *(podzakres od `1,800`)* | **„Top Band”** | Pasmo **nocne** (zwłaszcza zimą). Wymaga ogromnych anten i ma dużo szumów atmosferycznych; zasięg regionalny i nocne DX. |
| **`80 m`** | `3,500 – 3,800 MHz` *(w USA do `4,0 MHz`)* | **Wół roboczy łączności regionalnych** | W dzień pochłaniane przez warstwę D; wieczorem i **nocą** świetne do rozmów krajowych/europejskich (*ragchewing*, sieci kryzysowe). Latem sporo trzasków od burz. |
| **`40 m`** | `7,000 – 7,200 MHz` *(w USA do `7,3 MHz`)* | **Najbardziej niezawodne pasmo 24/7** | W dzień dobrze niesie regionalnie (m.in. `NVIS`), a **nocą** otwiera się na dalekie DX międzykontynentalne. Prawie zawsze „żyje”. |
| **`30 m`** | `10,100 – 10,150 MHz` | **Pasmo WARC (bez głosu)** | Wąskie pasmo **wyłącznie na telegrafię (`CW`) i emisje cyfrowe** (np. `FT8`, `RTTY`) — brak rozmów głosowych (`SSB`). Świetne do cichego, globalnego DX cyfrowego. |
| **`20 m`** | `14,000 – 14,350 MHz` | **„Król DX” (*The King of DX*)** | Główne międzynarodowe pasmo **dzienne** na łączności międzykontynentalne (w szczycie cyklu słonecznego otwarte nawet niemal całą dobę). |
| **`17 m`** | `18,068 – 18,168 MHz` | **Spokojniejsza alternatywa dla `20 m`** | Pasmo WARC (bez dużych zawodów głosowych). Świetne do dziennego DX, gdy `20 m` jest zatłoczone lub zmienia się propagacja. |
| **`15 m`** | `21,000 – 21,450 MHz` | **Pasmo wysokiego cyklu słonecznego** | Mocno zależne od aktywności Słońca — przy wysokim `SFI` daje znakomite dzienne łączności na cały świat. |
| **`12 m`** | `24,890 – 24,990 MHz` | **Górne pasmo WARC** | Zachowuje się podobnie jak `15 m` i `10 m` — ożywa w dzień przy wysokiej aktywności słonecznej, z mniejszym tłokiem niż na głównych pasmach. |
| **`10 m`** | `28,000 – 29,700 MHz` | **Pomost między `HF` a `VHF`** | Najwyższe pasmo `HF`. W minimum słonecznym bywa zupełnie głuche, ale w szczycie cyklu słonecznego pozwala na globalne DX nawet z małą mocą (`QRP`) lub z auta (mieści też segment `FM` na górze pasma). |

### Pasma `VHF` i `UHF` (łączność lokalna, linia wzroku i przemienniki)

Te pasma przebijają jonosferę (nie odbiera ich zwykły odbiornik HF jak Tecsun PL-330 — wymagają radia `VHF`/`UHF` lub skanera/SDR).

| Pasmo | Zakres w Polsce (IARU R1) | Rola i przydomek | Charakterystyka |
| :--- | :--- | :--- | :--- |
| **`6 m`** | `50,000 – 52,000 MHz` *(w USA/AU do `54 MHz`)* | **„The Magic Band”** | Na granicy `HF`/`VHF`. Zazwyczaj ciche i lokalne jak `VHF`, ale podczas letnich zjawisk ***Sporadic-E*** nagle otwiera się na łączności krajowe i międzynarodowe nawet przy małej mocy. |
| **`2 m`** | `144,000 – 146,000 MHz` *(w USA do `148 MHz`)* | **Główne pasmo lokalne `VHF`** | Najpopularniejsze pasmo do łączności lokalnych, ręczniaków, aut i sieci **przemienników** (na wzgórzach/wieżach). W Polsce główne wywołanie `FM` to `145,500 MHz` (w filmie podano amerykańskie `146,520 MHz`). |
| **`70 cm`** | `430,000 – 440,000 MHz` *(w USA `420–450 MHz`)* | **Miejskie pasmo `UHF`** | Krótsze anteny niż na `2 m`; gorzej przebija się przez gęsty las, ale **znacznie lepiej przenika przez beton i zabudowę miejską**. Popularne do przemienników oraz cyfrowego głosu (**DMR**, D-STAR, Fusion). |
