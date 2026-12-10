---
title: Podstawy częstotliwości radiowych, DX i skok fal średnich
topic: radio
tags:
  - radio
  - frequencies
  - dx
  - mw
updated: 2026-12-10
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
